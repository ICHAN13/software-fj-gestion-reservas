"""
gestor.py
-----------
GestorSistema: orquesta clientes, servicios y reservas mediante listas
internas (sin bases de datos). Encapsula las operaciones de alto nivel
y garantiza que cualquier error sea registrado en el log, manteniendo
la aplicación siempre activa y estable.
"""

from typing import List, Optional

from excepciones import SoftwareFJError
from logger_config import logger
from modelos import Cliente, Reserva, Servicio


class GestorSistema:
    """Coordina el ciclo de vida de clientes, servicios y reservas de
    Software FJ utilizando exclusivamente listas en memoria."""

    def __init__(self):
        self._clientes: List[Cliente] = []
        self._servicios: List[Servicio] = []
        self._reservas: List[Reserva] = []

    # ----------------------------------------------------------------- clientes
    def registrar_cliente(self, nombre: str, documento: str, correo: str, telefono: str) -> Optional[Cliente]:
        """Crea y registra un cliente. Si los datos son inválidos, se
        captura la excepción, se registra en el log y se devuelve None
        sin detener la ejecución del sistema."""
        try:
            cliente = Cliente(nombre, documento, correo, telefono)
        except SoftwareFJError as error:
            logger.error("Registro de cliente fallido (%s): %s", documento, error)
            return None
        else:
            self._clientes.append(cliente)
            logger.info("Cliente registrado: %s", cliente.mostrar_informacion())
            return cliente

    def buscar_cliente(self, documento: str) -> Optional[Cliente]:
        return next((c for c in self._clientes if c.documento == documento), None)

    @property
    def clientes(self) -> List[Cliente]:
        return list(self._clientes)

    # ----------------------------------------------------------------- servicios
    def registrar_servicio(self, clase_servicio, *args, **kwargs) -> Optional[Servicio]:
        """Crea y registra cualquier subclase de Servicio. Permite
        reutilizar un único método para los tres tipos de servicios
        gracias al polimorfismo."""
        try:
            servicio = clase_servicio(*args, **kwargs)
        except SoftwareFJError as error:
            logger.error("Registro de servicio fallido (%s): %s", clase_servicio.__name__, error)
            return None
        else:
            self._servicios.append(servicio)
            logger.info("Servicio registrado: %s", servicio.mostrar_informacion())
            return servicio

    @property
    def servicios(self) -> List[Servicio]:
        return list(self._servicios)

    # ------------------------------------------------------------------ reservas
    def crear_reserva(self, cliente: Cliente, servicio: Servicio, duracion: float, **parametros_costo) -> Optional[Reserva]:
        """Crea una reserva, la procesa y, si todo es correcto, la
        confirma. Cualquier excepción queda registrada y el sistema
        continúa funcionando."""
        try:
            if cliente is None or servicio is None:
                raise SoftwareFJError("Cliente y servicio son obligatorios para crear una reserva.")
            reserva = Reserva(cliente, servicio, duracion, **parametros_costo)
        except SoftwareFJError as error:
            logger.error("Creación de reserva fallida: %s", error)
            return None

        try:
            exito = reserva.procesar()
        except SoftwareFJError as error:
            logger.error("Procesamiento de reserva #%s interrumpido: %s", reserva.id, error)
            self._reservas.append(reserva)  # se guarda igualmente con estado FALLIDA
            return reserva

        if exito:
            reserva.confirmar()
        self._reservas.append(reserva)
        return reserva

    def cancelar_reserva(self, id_reserva: int, motivo: str = "Solicitud del cliente") -> bool:
        reserva = next((r for r in self._reservas if r.id == id_reserva), None)
        if reserva is None:
            logger.error("No se encontró la reserva #%s para cancelar.", id_reserva)
            return False
        return reserva.cancelar(motivo)

    @property
    def reservas(self) -> List[Reserva]:
        return list(self._reservas)

    # ------------------------------------------------------------------ reportes
    def generar_reporte(self) -> str:
        lineas = ["=" * 70, "REPORTE GENERAL - SOFTWARE FJ", "=" * 70]

        lineas.append(f"\nClientes registrados ({len(self._clientes)}):")
        for cliente in self._clientes:
            lineas.append(f"  - {cliente.mostrar_informacion()}")

        lineas.append(f"\nServicios registrados ({len(self._servicios)}):")
        for servicio in self._servicios:
            lineas.append(f"  - {servicio.mostrar_informacion()}")

        lineas.append(f"\nReservas registradas ({len(self._reservas)}):")
        for reserva in self._reservas:
            lineas.append(f"  - {reserva.mostrar_informacion()}")

        exitosas = sum(1 for r in self._reservas if r.estado.value == "CONFIRMADA")
        fallidas = sum(1 for r in self._reservas if r.estado.value == "FALLIDA")
        canceladas = sum(1 for r in self._reservas if r.estado.value == "CANCELADA")
        lineas.append(
            f"\nResumen de reservas -> Confirmadas: {exitosas} | Fallidas: {fallidas} | Canceladas: {canceladas}"
        )
        lineas.append("=" * 70)
        return "\n".join(lineas)
