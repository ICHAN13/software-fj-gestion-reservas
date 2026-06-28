# Software FJ — Sistema Integral de Gestión de Clientes, Servicios y Reservas

Proyecto desarrollado para el curso **Programación (213023)** de la
Universidad Nacional Abierta y a Distancia (UNAD), componente práctico
**Fase 4 — Prácticas simuladas**, Anexo 3 — Ejercicio 1.

## 1. Descripción

Sistema orientado a objetos, **sin uso de bases de datos**, que permite
gestionar clientes, servicios (reservas de salas, alquiler de equipos y
asesorías especializadas) y reservas para la empresa ficticia
**Software FJ**. El sistema implementa de forma rigurosa:

- **Abstracción**: clases abstractas `EntidadBase` y `Servicio`.
- **Herencia**: `Cliente`, `Reserva` y los tres servicios especializados
  heredan de `EntidadBase`; `ReservaSalaServicio`, `AlquilerEquipoServicio`
  y `AsesoriaEspecializadaServicio` heredan de `Servicio`.
- **Polimorfismo**: cada servicio sobrescribe `calcular_costo()`,
  `describir()` y `validar_parametros()` con su propia lógica.
- **Encapsulación**: atributos privados con propiedades (`@property`)
  y validaciones en los *setters* (especialmente en `Cliente`).
- **Manejo avanzado de excepciones**: excepciones personalizadas,
  `try/except`, `try/except/else`, `try/except/finally` y encadenamiento
  de excepciones (`raise ... from ...`).
- **Métodos sobrecargados** (simulados, ya que Python no soporta
  sobrecarga nativa): `calcular_costo()` admite distintas combinaciones
  de parámetros opcionales (horas/días, impuesto, descuento, seguro,
  urgencia).
- **Registro de eventos y errores** en archivo de logs
  (`logs/eventos_errores.log`), sin interrumpir la ejecución del sistema.

## 2. Estructura del proyecto

```
software_fj/
├── main.py                      # Punto de entrada: simula 14 operaciones
├── gestor.py                    # GestorSistema: listas internas y orquestación
├── excepciones.py               # Jerarquía de excepciones personalizadas
├── logger_config.py             # Configuración del logging a archivo
├── modelos/
│   ├── __init__.py
│   ├── entidad.py                # Clase abstracta EntidadBase
│   ├── cliente.py                # Clase Cliente (encapsulación + validaciones)
│   ├── servicio.py               # Clase abstracta Servicio
│   ├── reserva_sala.py           # Servicio especializado: salas
│   ├── alquiler_equipo.py        # Servicio especializado: equipos
│   ├── asesoria_especializada.py # Servicio especializado: asesorías
│   └── reserva.py                # Clase Reserva (confirmar/cancelar/procesar)
├── tests/
│   └── test_sistema.py          # Pruebas unitarias (unittest)
├── logs/                        # Carpeta generada en tiempo de ejecución
├── .gitignore
└── README.md
```

## 3. Requisitos

- Python 3.10 o superior (no se requieren librerías externas, solo la
  biblioteca estándar: `abc`, `enum`, `logging`, `re`, `itertools`).

## 4. Ejecución

```bash
# Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd software_fj

# Ejecutar la simulación principal
python main.py

# Ejecutar las pruebas unitarias
python -m unittest discover tests -v
```

Al finalizar la ejecución, revise el archivo `logs/eventos_errores.log`
para consultar el detalle de cada evento y error registrado durante la
simulación.

## 5. Operaciones simuladas en `main.py`

`main.py` ejecuta 14 operaciones completas (más de las 10 exigidas),
incluyendo:

1–2. Registro de clientes válidos.
3–4. Registro de clientes inválidos (documento con letras, correo mal formado).
5–6. Creación correcta de servicios (sala, equipo).
7. Creación incorrecta de un servicio (costo base negativo).
7b. Creación correcta de un servicio adicional (asesoría).
8–9. Reservas exitosas (sala con impuesto, equipo con seguro y descuento).
10. Reserva fallida (excede la capacidad de la sala).
11. Reserva fallida (servicio no disponible).
12. Reserva exitosa (asesoría urgente).
13. Cancelación válida de una reserva.
14. Intento de doble cancelación (operación no permitida).

En todos los casos la aplicación **continúa ejecutándose sin
interrupciones**, registrando cada evento/error en el log.

## 6. Autores

Grupo colaborativo — Curso Programación (213023) — UNAD.
_(Reemplazar con los nombres de los integrantes del grupo)._

## 7. Licencia

Proyecto académico desarrollado con fines educativos para la UNAD.
