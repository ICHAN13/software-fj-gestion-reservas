"""
tests/test_sistema.py
------------------------
Pruebas unitarias básicas para verificar que las validaciones y el
manejo de excepciones funcionan correctamente. Ejecutar con:

    python -m unittest discover tests -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from excepciones import (  # noqa: E402
    CalculoInconsistenteError,
    ClienteInvalidoError,
    OperacionNoPermitidaError,
    ServicioNoDisponibleError,
)
from modelos import Cliente, ReservaSalaServicio, Reserva  # noqa: E402


class PruebasCliente(unittest.TestCase):
    def test_cliente_valido(self):
        cliente = Cliente("Ana Restrepo", "1010101010", "ana.restrepo@correo.com", "3001112233")
        self.assertEqual(cliente.nombre, "Ana Restrepo")

    def test_documento_con_letras_lanza_excepcion(self):
        with self.assertRaises(ClienteInvalidoError):
            Cliente("Ana Restrepo", "10A0101010", "ana.restrepo@correo.com", "3001112233")

    def test_correo_invalido_lanza_excepcion(self):
        with self.assertRaises(ClienteInvalidoError):
            Cliente("Ana Restrepo", "1010101010", "correo_invalido", "3001112233")


class PruebasServicio(unittest.TestCase):
    def test_costo_base_negativo_lanza_excepcion(self):
        with self.assertRaises(CalculoInconsistenteError):
            ReservaSalaServicio("Sala B", -1000, 5, "Piso 1")

    def test_calculo_costo_con_sobrecarga(self):
        sala = ReservaSalaServicio("Sala B", 10000, 5, "Piso 1")
        self.assertEqual(sala.calcular_costo(), 10000.0)
        self.assertEqual(sala.calcular_costo(2), 20000.0)
        self.assertEqual(sala.calcular_costo(2, impuesto=0.10), 22000.0)

    def test_servicio_no_disponible_lanza_excepcion(self):
        sala = ReservaSalaServicio("Sala B", 10000, 5, "Piso 1", disponible=False)
        with self.assertRaises(ServicioNoDisponibleError):
            sala.verificar_disponibilidad()


class PruebasReserva(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente("Luis Gómez", "1020304050", "luis.gomez@correo.com", "3009998877")
        self.sala = ReservaSalaServicio("Sala C", 20000, 8, "Piso 2")

    def test_reserva_exitosa(self):
        reserva = Reserva(self.cliente, self.sala, 2)
        self.assertTrue(reserva.procesar())
        self.assertTrue(reserva.confirmar())

    def test_reserva_excede_capacidad(self):
        reserva = Reserva(self.cliente, self.sala, 2, personas=100)
        with self.assertRaises(Exception):
            reserva.procesar()

    def test_doble_cancelacion(self):
        reserva = Reserva(self.cliente, self.sala, 1)
        reserva.procesar()
        reserva.confirmar()
        self.assertTrue(reserva.cancelar())
        self.assertFalse(reserva.cancelar())  # segunda cancelación: no permitida


if __name__ == "__main__":
    unittest.main()
