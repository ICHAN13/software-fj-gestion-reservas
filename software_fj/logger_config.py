"""
logger_config.py
------------------
Configuración centralizada del sistema de logging.

Todos los eventos relevantes (operaciones exitosas) y los errores
controlados (excepciones capturadas) se registran en el archivo
logs/eventos_errores.log, garantizando trazabilidad sin interrumpir
la ejecución del programa.
"""

import logging
import os

DIRECTORIO_LOGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
ARCHIVO_LOG = os.path.join(DIRECTORIO_LOGS, "eventos_errores.log")


def configurar_logger() -> logging.Logger:
    """Crea (si no existe) la carpeta de logs y devuelve un logger
    configurado para escribir tanto en archivo como en consola."""

    os.makedirs(DIRECTORIO_LOGS, exist_ok=True)

    logger = logging.getLogger("software_fj")
    logger.setLevel(logging.DEBUG)

    # Evita duplicar handlers si el logger ya fue configurado antes
    if logger.handlers:
        return logger

    formato = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )

    manejador_archivo = logging.FileHandler(ARCHIVO_LOG, encoding="utf-8")
    manejador_archivo.setLevel(logging.DEBUG)
    manejador_archivo.setFormatter(formato)

    manejador_consola = logging.StreamHandler()
    manejador_consola.setLevel(logging.INFO)
    manejador_consola.setFormatter(formato)

    logger.addHandler(manejador_archivo)
    logger.addHandler(manejador_consola)

    return logger


logger = configurar_logger()
