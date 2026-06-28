"""
modelos/reserva.py
---------------------
Clase Reserva: integra Cliente, Servicio, duración y estado. Implementa
confirmación, cancelación y procesamiento de la reserva, con manejo
avanzado de excepciones (try/except, try/except/else, try/except/finally
y encadenamiento de excepciones con 'raise ... from ...').
"""

from enum import Enum

from .cliente import Cliente
from .entidad import EntidadBase
from .servicio import Servicio
from excepciones import (
    OperacionNoPermitidaError,
    ReservaInvalidaError,
    ServicioNoDisponibleError,
)
from logger_config import logger


class EstadoReserva(str, Enum):
    PENDIENTE = "PENDIENTE"
    CONFIRMADA = "CONFIRMADA"
    CANCELADA = "CANCELADA"
    FALLIDA = "FALLIDA"


class Reserva(EntidadBase):
    """Representa la reserva de un servicio por parte de un cliente."""

    def __init__(self, cliente: Cliente, servicio: Servicio, duracion: float, **parametros_costo):
        super().__init__()

        # Validación de integridad de la reserva (cliente y servicio obligatorios)
        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError("La reserva requiere un objeto Cliente válido.")
        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError("La reserva requiere un objeto Servicio válido.")
        if duracion is None or duracion <= 0:
            raise ReservaInvalidaError("La duración de la reserva debe ser mayor que cero.")

        self._cliente = cliente
        self._servicio = servicio
        self._duracion = duracion
        self._parametros_costo = parametros_costo
        self._estado = EstadoReserva.PENDIENTE
        self._costo_total = None

        cliente.asociar_reserva(self.id)

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def servicio(self) -> Servicio:
        return self._servicio

    @property
    def estado(self) -> EstadoReserva:
        return self._estado

    @property
    def costo_total(self):
        return self._costo_total

    # ------------------------------------------------------------------
    def procesar(self) -> bool:
        """Calcula el costo, valida disponibilidad y deja la reserva en
        estado PENDIENTE lista para confirmar. Demuestra try/except/else
        y registro de eventos/errores sin detener la aplicación."""
        try:
            self._servicio.verificar_disponibilidad()
            self._servicio.validar_parametros(**self._parametros_costo, horas=self._duracion, dias=self._duracion)
            self._costo_total = self._servicio.calcular_costo(self._duracion, **{
                k: v for k, v in self._parametros_costo.items()
                if k in ("impuesto", "descuento", "con_seguro", "urgente")
            })
        except ServicioNoDisponibleError as error:
            self._estado = EstadoReserva.FALLIDA
            logger.error("Reserva #%s no procesada: %s", self.id, error)
            return False
        except Exception as error:
            # Encadenamiento de excepciones: se conserva la causa original
            # (error) dentro de una excepción de más alto nivel del dominio.
            self._estado = EstadoReserva.FALLIDA
            error_envuelto = ReservaInvalidaError(
                f"No fue posible procesar la reserva #{self.id}: {error}"
            )
            logger.error("Reserva #%s no procesada: %s", self.id, error_envuelto)
            raise error_envuelto from error
        else:
            logger.info(
                "Reserva #%s procesada correctamente. Costo calculado: $%.2f", self.id, self._costo_total
            )
            return True
        finally:
            # Este bloque se ejecuta siempre, exista o no error, garantizando
            # trazabilidad del intento de procesamiento.
            logger.debug("Intento de procesamiento finalizado para la reserva #%s.", self.id)

    # ------------------------------------------------------------------
    def confirmar(self) -> bool:
        """Confirma la reserva si fue previamente procesada con éxito."""
        try:
            if self._costo_total is None:
                raise OperacionNoPermitidaError(
                    f"La reserva #{self.id} no puede confirmarse sin haber sido procesada."
                )
            if self._estado == EstadoReserva.CANCELADA:
                raise OperacionNoPermitidaError(f"La reserva #{self.id} ya fue cancelada y no puede confirmarse.")
            if self._estado == EstadoReserva.FALLIDA:
                raise OperacionNoPermitidaError(f"La reserva #{self.id} falló y no puede confirmarse.")
        except OperacionNoPermitidaError as error:
            logger.error(str(error))
            return False
        else:
            self._estado = EstadoReserva.CONFIRMADA
            logger.info("Reserva #%s CONFIRMADA para el cliente %s.", self.id, self._cliente.nombre)
            return True
        finally:
            logger.debug("Intento de confirmación finalizado para la reserva #%s.", self.id)

    # ------------------------------------------------------------------
    def cancelar(self, motivo: str = "No especificado") -> bool:
        """Cancela la reserva, siempre que no esté ya cancelada."""
        try:
            if self._estado == EstadoReserva.CANCELADA:
                raise OperacionNoPermitidaError(f"La reserva #{self.id} ya se encontraba cancelada.")
        except OperacionNoPermitidaError as error:
            logger.warning(str(error))
            return False
        else:
            self._estado = EstadoReserva.CANCELADA
            logger.info("Reserva #%s CANCELADA. Motivo: %s", self.id, motivo)
            return True
        finally:
            logger.debug("Intento de cancelación finalizado para la reserva #%s.", self.id)

    # ------------------------------------------------------------------ polimorfismo
    def mostrar_informacion(self) -> str:
        costo = f"${self._costo_total:,.2f}" if self._costo_total is not None else "N/A"
        return (
            f"Reserva #{self.id} | Cliente: {self._cliente.nombre} | "
            f"Servicio: {self._servicio.nombre} | Duración: {self._duracion} | "
            f"Estado: {self._estado.value} | Costo: {costo}"
        )
