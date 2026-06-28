"""Paquete `modelos`: contiene la jerarquía de clases orientadas a objetos
del sistema Software FJ (entidades, cliente, servicios y reservas)."""

from .entidad import EntidadBase
from .cliente import Cliente
from .servicio import Servicio
from .reserva_sala import ReservaSalaServicio
from .alquiler_equipo import AlquilerEquipoServicio
from .asesoria_especializada import AsesoriaEspecializadaServicio
from .reserva import Reserva, EstadoReserva

__all__ = [
    "EntidadBase",
    "Cliente",
    "Servicio",
    "ReservaSalaServicio",
    "AlquilerEquipoServicio",
    "AsesoriaEspecializadaServicio",
    "Reserva",
    "EstadoReserva",
]
