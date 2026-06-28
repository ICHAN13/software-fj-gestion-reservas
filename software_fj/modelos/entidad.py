"""
modelos/entidad.py
--------------------
Clase abstracta que representa cualquier entidad general del sistema
(Cliente, Servicio, Reserva, etc.). Centraliza el comportamiento común:
identificador único autogenerado y fecha de creación. Obliga a las
clases hijas a implementar mostrar_informacion(), garantizando
polimorfismo en toda la jerarquía.
"""

import itertools
from abc import ABC, abstractmethod
from datetime import datetime


class EntidadBase(ABC):
    """Clase abstracta base para todas las entidades del sistema Software FJ."""

    _contador_id = itertools.count(1)

    def __init__(self):
        self._id = next(EntidadBase._contador_id)
        self._fecha_creacion = datetime.now()

    @property
    def id(self) -> int:
        return self._id

    @property
    def fecha_creacion(self) -> datetime:
        return self._fecha_creacion

    @abstractmethod
    def mostrar_informacion(self) -> str:
        """Cada entidad concreta debe describirse a sí misma en texto legible."""
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} id={self._id}>"
