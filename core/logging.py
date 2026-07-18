"""logging.py - Configuracion de logging estructurado."""

import logging
import sys

from typing import Any


def setup_logging() -> None:
    """Configura el logging para la aplicacion."""
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)-7s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    ))

    root = logging.getLogger()
    root.setLevel(logging.INFO)
    root.handlers.clear()
    root.addHandler(handler)

    # Silenciar logs muy verbosos de librerias externas
    logging.getLogger("passlib").setLevel(logging.WARNING)
    logging.getLogger("jose").setLevel(logging.WARNING)


def get_logger(name: str) -> Any:
    """Obtiene un logger con el nombre del modulo."""
    return logging.getLogger(name)
