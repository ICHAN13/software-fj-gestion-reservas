"""
modelos/asesoria_especializada.py
-------------------------------------
Servicio especializado: asesorías técnicas/profesionales.
"""

from .servicio import Servicio
from excepciones import CalculoInconsistenteError, OperacionNoPermitidaError, ParametroFaltanteError

NIVELES_VALIDOS = {"basico", "intermedio", "avanzado"}


class AsesoriaEspecializadaServicio(Servicio):
    """Servicio de asesoría especializada prestado por un consultor.
    Costo en función de las horas de asesoría, el nivel de complejidad
    y la urgencia del requerimiento."""

    def __init__(self, nombre: str, costo_base: float, especialista: str, nivel_complejidad: str, disponible: bool = True):
        super().__init__(nombre, costo_base, disponible)
        if not especialista:
            raise ParametroFaltanteError("El nombre del especialista es obligatorio.")
        nivel = (nivel_complejidad or "").strip().lower()
        if nivel not in NIVELES_VALIDOS:
            raise OperacionNoPermitidaError(
                f"Nivel de complejidad '{nivel_complejidad}' inválido. Use: {', '.join(NIVELES_VALIDOS)}."
            )
        self._especialista = especialista.strip()
        self._nivel_complejidad = nivel

    @property
    def especialista(self) -> str:
        return self._especialista

    @property
    def nivel_complejidad(self) -> str:
        return self._nivel_complejidad

    _RECARGO_NIVEL = {"basico": 0.0, "intermedio": 0.15, "avanzado": 0.30}

    # Sobrecarga simulada de calcular_costo:
    #   calcular_costo()                              -> 1 hora
    #   calcular_costo(4)                              -> 4 horas
    #   calcular_costo(4, urgente=True)                -> 4 horas con recargo de urgencia
    #   calcular_costo(4, impuesto=0.19, descuento=0.1) -> con impuesto y descuento
    def calcular_costo(self, horas: float = 1, *, impuesto: float = 0.0, descuento: float = 0.0, urgente: bool = False) -> float:
        if horas is None or horas <= 0:
            raise CalculoInconsistenteError("Las horas de asesoría deben ser mayores que cero.")
        if not (0 <= impuesto <= 1) or not (0 <= descuento <= 1):
            raise CalculoInconsistenteError("Impuesto y descuento deben estar expresados entre 0 y 1.")

        subtotal = self.costo_base * horas
        subtotal += subtotal * self._RECARGO_NIVEL[self._nivel_complejidad]
        if urgente:
            subtotal += subtotal * 0.20  # recargo fijo del 20% por urgencia
        subtotal -= subtotal * descuento
        subtotal += subtotal * impuesto

        if subtotal < 0:
            raise CalculoInconsistenteError("El cálculo del costo de la asesoría produjo un valor negativo.")
        return round(subtotal, 2)

    def validar_parametros(self, **kwargs) -> None:
        horas = kwargs.get("horas")
        if horas is not None and (not isinstance(horas, (int, float)) or horas <= 0):
            raise CalculoInconsistenteError("El parámetro 'horas' debe ser numérico y mayor que cero.")

    def describir(self) -> str:
        disponibilidad = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Asesoría] {self.nombre} | Especialista: {self._especialista} | "
            f"Nivel: {self._nivel_complejidad} | Costo base/hora: ${self.costo_base:,.2f} | "
            f"{disponibilidad}"
        )
