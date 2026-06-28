"""
modelos/alquiler_equipo.py
-----------------------------
Servicio especializado: alquiler de equipos tecnológicos.
"""

from .servicio import Servicio
from excepciones import CalculoInconsistenteError, OperacionNoPermitidaError, ParametroFaltanteError


class AlquilerEquipoServicio(Servicio):
    """Servicio de alquiler de equipos. Costo en función de los días de
    alquiler, con seguro opcional, impuestos y descuentos."""

    def __init__(self, nombre: str, costo_base: float, tipo_equipo: str, unidades_disponibles: int, disponible: bool = True):
        super().__init__(nombre, costo_base, disponible)
        if not tipo_equipo:
            raise ParametroFaltanteError("El tipo de equipo es obligatorio.")
        if not isinstance(unidades_disponibles, int) or unidades_disponibles < 0:
            raise CalculoInconsistenteError("Las unidades disponibles deben ser un entero no negativo.")
        self._tipo_equipo = tipo_equipo.strip()
        self._unidades_disponibles = unidades_disponibles

    @property
    def tipo_equipo(self) -> str:
        return self._tipo_equipo

    @property
    def unidades_disponibles(self) -> int:
        return self._unidades_disponibles

    def reservar_unidad(self):
        if self._unidades_disponibles <= 0:
            raise OperacionNoPermitidaError(f"No hay unidades disponibles de '{self.nombre}'.")
        self._unidades_disponibles -= 1

    def liberar_unidad(self):
        self._unidades_disponibles += 1

    # Sobrecarga simulada de calcular_costo mediante parámetros opcionales:
    #   calcular_costo()                                  -> 1 día
    #   calcular_costo(5)                                 -> 5 días
    #   calcular_costo(5, con_seguro=True)                -> 5 días + seguro (5%)
    #   calcular_costo(5, impuesto=0.19, descuento=0.05)  -> con impuesto y descuento
    def calcular_costo(self, dias: float = 1, *, impuesto: float = 0.0, descuento: float = 0.0, con_seguro: bool = False) -> float:
        if dias is None or dias <= 0:
            raise CalculoInconsistenteError("Los días de alquiler deben ser mayores que cero.")
        if not (0 <= impuesto <= 1) or not (0 <= descuento <= 1):
            raise CalculoInconsistenteError("Impuesto y descuento deben estar expresados entre 0 y 1.")

        subtotal = self.costo_base * dias
        if con_seguro:
            subtotal += subtotal * 0.05  # recargo fijo del 5% por seguro
        subtotal -= subtotal * descuento
        subtotal += subtotal * impuesto

        if subtotal < 0:
            raise CalculoInconsistenteError("El cálculo del costo del alquiler produjo un valor negativo.")
        return round(subtotal, 2)

    def validar_parametros(self, **kwargs) -> None:
        dias = kwargs.get("dias")
        if dias is not None and (not isinstance(dias, (int, float)) or dias <= 0):
            raise CalculoInconsistenteError("El parámetro 'dias' debe ser numérico y mayor que cero.")
        unidades = kwargs.get("unidades", 1)
        if not isinstance(unidades, int) or unidades <= 0:
            raise OperacionNoPermitidaError("Las unidades solicitadas deben ser un entero positivo.")
        if unidades > self._unidades_disponibles:
            raise OperacionNoPermitidaError(
                f"Solo hay {self._unidades_disponibles} unidades disponibles de '{self.nombre}'."
            )

    def describir(self) -> str:
        disponibilidad = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Equipo] {self.nombre} | Tipo: {self._tipo_equipo} | "
            f"Unidades disponibles: {self._unidades_disponibles} | "
            f"Costo base/día: ${self.costo_base:,.2f} | {disponibilidad}"
        )
