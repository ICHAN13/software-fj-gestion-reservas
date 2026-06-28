"""
modelos/cliente.py
---------------------
Clase Cliente: hereda de EntidadBase, encapsula los datos personales
mediante propiedades (getters/setters) y aplica validaciones estrictas,
lanzando ClienteInvalidoError cuando los datos no son correctos.
"""

import re

from .entidad import EntidadBase
from excepciones import ClienteInvalidoError

PATRON_CORREO = re.compile(r"^[\w.\-]+@[\w.\-]+\.\w+$")


class Cliente(EntidadBase):
    """Representa a un cliente de Software FJ con datos personales
    validados y encapsulados (atributos privados + propiedades)."""

    def __init__(self, nombre: str, documento: str, correo: str, telefono: str):
        super().__init__()
        # El orden importa: cada setter valida antes de asignar.
        self.nombre = nombre
        self.documento = documento
        self.correo = correo
        self.telefono = telefono
        self._activo = True
        self._historial_reservas = []  # lista interna de reservas asociadas

    # ---------------------------------------------------------------- nombre
    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not isinstance(valor, str) or not valor.strip():
            raise ClienteInvalidoError("El nombre del cliente es obligatorio y no puede estar vacío.")
        if len(valor.strip()) < 3:
            raise ClienteInvalidoError("El nombre debe tener al menos 3 caracteres.")
        if not all(parte.isalpha() or parte.isspace() for parte in valor):
            raise ClienteInvalidoError("El nombre solo puede contener letras y espacios.")
        self._nombre = valor.strip().title()

    # -------------------------------------------------------------- documento
    @property
    def documento(self) -> str:
        return self._documento

    @documento.setter
    def documento(self, valor: str):
        if not isinstance(valor, str) or not valor.isdigit():
            raise ClienteInvalidoError(f"El documento '{valor}' debe contener únicamente números.")
        if not (6 <= len(valor) <= 12):
            raise ClienteInvalidoError("El documento debe tener entre 6 y 12 dígitos.")
        self._documento = valor

    # ----------------------------------------------------------------- correo
    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str):
        if not isinstance(valor, str) or not PATRON_CORREO.match(valor):
            raise ClienteInvalidoError(f"El correo '{valor}' no tiene un formato válido.")
        self._correo = valor.lower()

    # --------------------------------------------------------------- telefono
    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str):
        if not isinstance(valor, str) or not valor.isdigit():
            raise ClienteInvalidoError("El teléfono debe contener únicamente números.")
        if len(valor) < 7 or len(valor) > 10:
            raise ClienteInvalidoError("El teléfono debe tener entre 7 y 10 dígitos.")
        self._telefono = valor

    # --------------------------------------------------------------- activo
    @property
    def activo(self) -> bool:
        return self._activo

    def desactivar(self):
        self._activo = False

    def asociar_reserva(self, id_reserva: int):
        self._historial_reservas.append(id_reserva)

    @property
    def historial_reservas(self):
        return list(self._historial_reservas)  # copia defensiva

    # ------------------------------------------------------------ polimorfismo
    def mostrar_informacion(self) -> str:
        estado = "Activo" if self._activo else "Inactivo"
        return (
            f"Cliente #{self.id} | {self.nombre} | Doc: {self.documento} | "
            f"{self.correo} | Tel: {self.telefono} | Estado: {estado} | "
            f"Reservas asociadas: {len(self._historial_reservas)}"
        )
