"""
conection.py - Punto de entrada unificado para conexiones a PostgreSQL

Ahora delega en database.pool para usar connection pooling.
Las funciones create_conection() y close_conection() mantienen
compatibilidad con el codigo existente.

Nota: Los nuevos modulos deben importar directamente de database.pool:
  from database.pool import get_connection, return_connection
"""

from database.pool import get_connection, return_connection


def create_conection():
    """Wrapper backward-compatible. Retorna una conexion del pool."""
    return get_connection()


def close_conection(conn):
    """Wrapper backward-compatible. Devuelve la conexion al pool."""
    return_connection(conn)
