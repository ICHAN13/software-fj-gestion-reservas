"""
modelos/reserva_sala.py
--------------------------
Servicio especializado: Reserva de salas de reunión/capacitación.
"""

from .servicio import Servicio
from excepciones import CalculoInconsistenteError, OperacionNoPermitidaError, ParametroFaltanteError


class ReservaSalaServicio(Servicio):
    """Servicio de reserva de salas. Costo en función de las horas
    reservadas, con impuestos y descuentos opcionales."""

    def __init__(self, nombre: str, costo_base: float, capacidad_personas: int, ubicacion: str, disponible: bool = True):
        super().__init__(nombre, costo_base, disponible)
        if capacidad_personas is None or ubicacion is None:
            raise ParametroFaltanteError("La capacidad y la ubicación de la sala son obligatorias.")
        if not isinstance(capacidad_personas, int) or capacidad_personas <= 0:
            raise CalculoInconsistenteError("La capacidad de la sala debe ser un entero positivo.")
        self._capacidad_personas = capacidad_personas
        self._ubicacion = ubicacion.strip()

    @property
    def capacidad_personas(self) -> int:
        return self._capacidad_personas

    @property
    def ubicacion(self) -> str:
        return self._ubicacion

    # --------------------------------------------------------------------
    # "Sobrecarga" de calcular_costo: Python no soporta sobrecarga nativa
    # de métodos (no existen firmas múltiples como en Java/C#), por lo que
    # se simula mediante parámetros opcionales y *args/**kwargs. De esta
    # forma calcular_costo() puede invocarse de varias formas equivalentes
    # a "métodos sobrecargados":
    #   servicio.calcular_costo()                     -> 1 hora, sin impuestos/descuentos
    #   servicio.calcular_costo(3)                     -> 3 horas
    #   servicio.calcular_costo(3, impuesto=0.19)      -> 3 horas + IVA
    #   servicio.calcular_costo(3, descuento=0.10)     -> 3 horas con descuento
    # --------------------------------------------------------------------
    def calcular_costo(self, horas: float = 1, *, impuesto: float = 0.0, descuento: float = 0.0) -> float:
        if horas is None or horas <= 0:
            raise CalculoInconsistenteError("Las horas reservadas deben ser un valor mayor que cero.")
        if not (0 <= impuesto <= 1) or not (0 <= descuento <= 1):
            raise CalculoInconsistenteError("Impuesto y descuento deben estar expresados entre 0 y 1.")

        subtotal = self.costo_base * horas
        subtotal -= subtotal * descuento
        subtotal += subtotal * impuesto

        if subtotal < 0:
            raise CalculoInconsistenteError("El cálculo del costo de la sala produjo un valor negativo.")
        return round(subtotal, 2)

    def validar_parametros(self, **kwargs) -> None:
        horas = kwargs.get("horas")
        if horas is not None and (not isinstance(horas, (int, float)) or horas <= 0):
            raise CalculoInconsistenteError("El parámetro 'horas' debe ser numérico y mayor que cero.")
        personas = kwargs.get("personas")
        if personas is not None:
            if not isinstance(personas, int) or personas <= 0:
                raise OperacionNoPermitidaError("El número de personas debe ser un entero positivo.")
            if personas > self._capacidad_personas:
                raise OperacionNoPermitidaError(
                    f"La sala '{self.nombre}' tiene capacidad para {self._capacidad_personas} "
                    f"personas; se solicitaron {personas}."
                )

    def describir(self) -> str:
        disponibilidad = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Sala] {self.nombre} | Ubicación: {self._ubicacion} | "
            f"Capacidad: {self._capacidad_personas} personas | "
            f"Costo base/hora: ${self.costo_base:,.2f} | {disponibilidad}"
        )
