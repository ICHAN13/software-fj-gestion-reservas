"""
modelos/servicio.py
----------------------
Clase abstracta Servicio: define el contrato que deben cumplir todos los
servicios ofrecidos por Software FJ (reservas de salas, alquiler de
equipos, asesorías especializadas). Cada subclase debe sobrescribir
calcular_costo(), describir() y validar_parametros(), demostrando
polimorfismo real sobre una misma jerarquía de clases.
"""

from abc import abstractmethod

from .entidad import EntidadBase
from excepciones import (
    CalculoInconsistenteError,
    ParametroFaltanteError,
    ServicioNoDisponibleError,
)


class Servicio(EntidadBase):
    """Clase abstracta que representa cualquier servicio ofrecido por
    Software FJ."""

    def __init__(self, nombre: str, costo_base: float, disponible: bool = True):
        super().__init__()
        if not nombre or not isinstance(nombre, str):
            raise ParametroFaltanteError("El nombre del servicio es obligatorio.")
        if costo_base is None:
            raise ParametroFaltanteError("El costo base del servicio es obligatorio.")
        try:
            costo_base = float(costo_base)
        except (TypeError, ValueError) as error:
            raise CalculoInconsistenteError(
                f"El costo base '{costo_base}' no es un valor numérico válido."
            ) from error
        if costo_base <= 0:
            raise CalculoInconsistenteError("El costo base debe ser mayor que cero.")

        self._nombre = nombre.strip()
        self._costo_base = costo_base
        self._disponible = disponible

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def costo_base(self) -> float:
        return self._costo_base

    @property
    def disponible(self) -> bool:
        return self._disponible

    def cambiar_disponibilidad(self, disponible: bool):
        self._disponible = bool(disponible)

    def verificar_disponibilidad(self):
        """Lanza ServicioNoDisponibleError si el servicio no puede prestarse."""
        if not self._disponible:
            raise ServicioNoDisponibleError(
                f"El servicio '{self._nombre}' no está disponible actualmente."
            )

    # ---------------------------------------------------------- métodos abstractos
    @abstractmethod
    def calcular_costo(self, *args, **kwargs) -> float:
        """Cada servicio especializado define su propia fórmula de costo."""
        raise NotImplementedError

    @abstractmethod
    def describir(self) -> str:
        """Descripción específica del servicio especializado."""
        raise NotImplementedError

    @abstractmethod
    def validar_parametros(self, **kwargs) -> None:
        """Valida los parámetros propios de cada tipo de servicio."""
        raise NotImplementedError

    # ------------------------------------------------------------ polimorfismo
    def mostrar_informacion(self) -> str:
        return self.describir()
