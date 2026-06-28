"""
main.py
---------
Punto de entrada del sistema. Simula al menos 10 operaciones completas
(registros válidos e inválidos de clientes, creación correcta e
incorrecta de servicios, y reservas exitosas y fallidas), demostrando
que la aplicación se mantiene activa y estable ante cualquier error.

Ejecutar con:
    python main.py
"""

from gestor import GestorSistema
from logger_config import logger
from modelos import AlquilerEquipoServicio, AsesoriaEspecializadaServicio, ReservaSalaServicio


def separador(titulo: str):
    print("\n" + "-" * 70)
    print(titulo)
    print("-" * 70)


def main():
    gestor = GestorSistema()
    logger.info("===== INICIO DE LA SIMULACIÓN - SOFTWARE FJ =====")

    # ============================================================
    # BLOQUE 1: Registro de clientes (operaciones 1 a 4)
    # ============================================================
    separador("1-4. REGISTRO DE CLIENTES (válidos e inválidos)")

    # 1. Cliente válido
    cliente1 = gestor.registrar_cliente("Laura Gómez", "1042587963", "laura.gomez@correo.com", "3001234567")
    print("Operación 1 (válida):", cliente1.mostrar_informacion() if cliente1 else "FALLÓ")

    # 2. Cliente válido
    cliente2 = gestor.registrar_cliente("Andrés Pérez", "1098745632", "andres.perez@correo.com", "3109876543")
    print("Operación 2 (válida):", cliente2.mostrar_informacion() if cliente2 else "FALLÓ")

    # 3. Cliente inválido: documento con letras
    cliente3 = gestor.registrar_cliente("Carlos Ruiz", "10A4587", "carlos.ruiz@correo.com", "3201112233")
    print("Operación 3 (inválida - documento con letras):", "Registrado" if cliente3 else "Rechazado y registrado en logs")

    # 4. Cliente inválido: correo mal formado
    cliente4 = gestor.registrar_cliente("María Torres", "1076543210", "maria.torres-correo.com", "3157654321")
    print("Operación 4 (inválida - correo mal formado):", "Registrado" if cliente4 else "Rechazado y registrado en logs")

    # ============================================================
    # BLOQUE 2: Creación de servicios (operaciones 5 a 7)
    # ============================================================
    separador("5-7. CREACIÓN DE SERVICIOS (correcta e incorrecta)")

    # 5. Servicio válido: sala de reuniones
    sala = gestor.registrar_servicio(
        ReservaSalaServicio, nombre="Sala Ejecutiva A", costo_base=50000, capacidad_personas=10, ubicacion="Piso 3"
    )
    print("Operación 5 (válida):", sala.mostrar_informacion() if sala else "FALLÓ")

    # 6. Servicio válido: alquiler de equipo
    equipo = gestor.registrar_servicio(
        AlquilerEquipoServicio, nombre="Videobeam Epson X200", costo_base=35000, tipo_equipo="Videoproyector", unidades_disponibles=3
    )
    print("Operación 6 (válida):", equipo.mostrar_informacion() if equipo else "FALLÓ")

    # 7. Servicio inválido: costo base negativo
    servicio_invalido = gestor.registrar_servicio(
        AlquilerEquipoServicio, nombre="Portátil Dell", costo_base=-20000, tipo_equipo="Computador", unidades_disponibles=2
    )
    print("Operación 7 (inválida - costo negativo):", "Registrado" if servicio_invalido else "Rechazado y registrado en logs")

    # 7b. Servicio válido adicional: asesoría especializada
    asesoria = gestor.registrar_servicio(
        AsesoriaEspecializadaServicio,
        nombre="Asesoría en Ciberseguridad",
        costo_base=80000,
        especialista="Ing. Pedro Sánchez",
        nivel_complejidad="avanzado",
    )
    print("Operación 7b (válida):", asesoria.mostrar_informacion() if asesoria else "FALLÓ")

    # ============================================================
    # BLOQUE 3: Reservas (operaciones 8 a 12)
    # ============================================================
    separador("8-12. CREACIÓN DE RESERVAS (exitosas y fallidas)")

    # 8. Reserva exitosa: sala, con impuesto
    reserva1 = gestor.crear_reserva(cliente1, sala, 3, impuesto=0.19, personas=8)
    print("Operación 8 (reserva exitosa):", reserva1.mostrar_informacion() if reserva1 else "FALLÓ")

    # 9. Reserva exitosa: equipo, con seguro y descuento
    reserva2 = gestor.crear_reserva(cliente2, equipo, 2, con_seguro=True, descuento=0.10, unidades=1)
    print("Operación 9 (reserva exitosa):", reserva2.mostrar_informacion() if reserva2 else "FALLÓ")

    # 10. Reserva fallida: excede la capacidad de la sala
    reserva3 = gestor.crear_reserva(cliente1, sala, 1, personas=50)
    print("Operación 10 (reserva fallida - excede capacidad):", reserva3.mostrar_informacion() if reserva3 else "FALLÓ")

    # 11. Reserva fallida: servicio no disponible
    sala.cambiar_disponibilidad(False)
    reserva4 = gestor.crear_reserva(cliente2, sala, 2)
    print("Operación 11 (reserva fallida - servicio no disponible):", reserva4.mostrar_informacion() if reserva4 else "FALLÓ")
    sala.cambiar_disponibilidad(True)  # se restaura para futuras pruebas

    # 12. Reserva exitosa adicional: asesoría urgente
    reserva5 = gestor.crear_reserva(cliente2, asesoria, 4, urgente=True, impuesto=0.19)
    print("Operación 12 (reserva exitosa):", reserva5.mostrar_informacion() if reserva5 else "FALLÓ")

    # ============================================================
    # BLOQUE 4: Cancelación y reintentos (operaciones 13 y 14)
    # ============================================================
    separador("13-14. CANCELACIÓN Y MANEJO DE OPERACIONES NO PERMITIDAS")

    # 13. Cancelación válida de una reserva confirmada
    if reserva1:
        exito_cancelacion = gestor.cancelar_reserva(reserva1.id, motivo="Cambio de agenda del cliente")
        print("Operación 13 (cancelación válida):", "Cancelada" if exito_cancelacion else "No se pudo cancelar")

    # 14. Intento de cancelar dos veces la misma reserva (operación no permitida)
    if reserva1:
        exito_doble_cancelacion = gestor.cancelar_reserva(reserva1.id, motivo="Intento repetido")
        print("Operación 14 (doble cancelación - no permitida):", "Cancelada" if exito_doble_cancelacion else "Rechazada y registrada en logs")

    # ============================================================
    # REPORTE FINAL
    # ============================================================
    separador("REPORTE FINAL DEL SISTEMA")
    print(gestor.generar_reporte())

    logger.info("===== FIN DE LA SIMULACIÓN - SOFTWARE FJ =====")
    print("\nLa simulación finalizó sin interrupciones. Revise 'logs/eventos_errores.log' para el detalle completo.")


if __name__ == "__main__":
    main()
