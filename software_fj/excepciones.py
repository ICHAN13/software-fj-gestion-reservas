"""
excepciones.py
----------------
Jerarquía de excepciones personalizadas para el sistema Software FJ.

Todas las excepciones propias del dominio heredan de SoftwareFJError,
lo que permite capturarlas de forma genérica (except SoftwareFJError)
o de forma específica (except ClienteInvalidoError), según se requiera.
"""

from datetime import datetime


class SoftwareFJError(Exception):
    """Excepción base de la aplicación. Todas las excepciones propias del
    dominio de Software FJ deben heredar de esta clase."""

    def __init__(self, mensaje: str):
        self.mensaje = mensaje
        self.momento = datetime.now()
        super().__init__(self.mensaje)

    def __str__(self):
        return f"[{self.momento:%Y-%m-%d %H:%M:%S}] {self.mensaje}"


class ClienteInvalidoError(SoftwareFJError):
    """Se produce cuando los datos de un cliente no cumplen las
    validaciones (nombre, documento, correo, teléfono, etc.)."""
    pass


class ParametroFaltanteError(SoftwareFJError):
    """Se produce cuando un parámetro obligatorio no fue suministrado
    al crear o invocar un servicio/reserva."""
    pass


class ServicioNoDisponibleError(SoftwareFJError):
    """Se produce cuando se intenta operar sobre un servicio que no
    está disponible o no existe en el catálogo."""
    pass


class OperacionNoPermitidaError(SoftwareFJError):
    """Se produce cuando se intenta ejecutar una operación que no es
    válida en el estado actual del objeto (p. ej. cancelar una reserva
    ya finalizada)."""
    pass


class ReservaInvalidaError(SoftwareFJError):
    """Se produce cuando los datos o el estado de una reserva son
    inconsistentes (duración inválida, cliente/servicio nulos, etc.)."""
    pass


class CalculoInconsistenteError(SoftwareFJError):
    """Se produce cuando el resultado de un cálculo de costos es
    matemáticamente inconsistente (negativo, no numérico, etc.)."""
    pass
