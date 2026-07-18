"""
pool.py - Connection pooling para PostgreSQL con context managers.

Proposito:
  Evita abrir/cerrar conexion en cada request. Reutiliza un pool de
  conexiones, lo que reduce latencia y carga en la BD.

Uso:
  from database.pool import get_connection, return_connection, connection_context

  # Forma segura (recommendada):
  with connection_context() as conn:
      cur = conn.cursor()
      cur.execute("SELECT 1")

  # Forma manual:
  conn = get_connection()
  try:
      ...
  finally:
      return_connection(conn)
"""

from contextlib import contextmanager
from psycopg2.pool import SimpleConnectionPool
from psycopg2 import OperationalError
from decouple import config

_pool = None


def configure_pool(
    dbname: str | None = None,
    port: int | None = None,
    host: str | None = None,
    user: str | None = None,
    password: str | None = None,
    minconn: int = 2,
    maxconn: int = 10,
):
    """Configura el pool con parametros explicitos (util para tests)."""
    global _pool
    if _pool is not None:
        _pool.closeall()
    _pool = SimpleConnectionPool(
        minconn=minconn,
        maxconn=maxconn,
        dbname=dbname or config('DB_NAME'),
        port=port or config('DB_PORT', default=5432, cast=int),
        host=host or config('DB_HOST', default='localhost'),
        user=user or config('DB_USER', default='postgres'),
        password=password or config('DB_PASSWORD', default=''),
    )


def _create_pool():
    """Crea el pool de conexiones con los parametros del .env."""
    global _pool
    try:
        _pool = SimpleConnectionPool(
            minconn=2,
            maxconn=10,
            dbname=config('DB_NAME'),
            port=config('DB_PORT', default=5432, cast=int),
            host=config('DB_HOST', default='localhost'),
            user=config('DB_USER', default='postgres'),
            password=config('DB_PASSWORD', default=''),
        )
    except OperationalError as e:
        raise RuntimeError(f"Error creando pool de conexiones: {e}") from e


def get_connection():
    """Obtiene una conexion del pool. Crea el pool si no existe."""
    global _pool
    if _pool is None:
        _create_pool()
    try:
        return _pool.getconn()
    except Exception as e:
        raise RuntimeError(f"Error obteniendo conexion del pool: {e}") from e


def return_connection(conn):
    """Devuelve la conexion al pool para ser reutilizada."""
    global _pool
    if _pool and conn:
        _pool.putconn(conn)


def close_all():
    """Cierra todas las conexiones del pool (util al apagar la app)."""
    global _pool
    if _pool:
        _pool.closeall()
        _pool = None


@contextmanager
def connection_context():
    """Context manager que garantiza devolver la conexion al pool."""
    conn = get_connection()
    try:
        yield conn
    finally:
        return_connection(conn)
