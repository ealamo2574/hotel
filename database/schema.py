"""schema.py - Gestion del esquema de base de datos."""

import os
from database.pool import connection_context


def run_schema():
    """Ejecuta el schema SQL para crear las tablas."""
    path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        cur.close()


def run_seed():
    """Ejecuta el seed SQL para insertar datos de prueba."""
    path = os.path.join(os.path.dirname(__file__), "seed.sql")
    with open(path, "r", encoding="utf-8") as f:
        sql = f.read()
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        cur.close()
