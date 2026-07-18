"""cleanup.py - Limpieza de la base de datos de test."""

from database.pool import connection_context


def truncate_all():
    """Elimina todos los datos de todas las tablas."""
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute("""
            TRUNCATE TABLE reserva, cliente, users, habitacion RESTART IDENTITY CASCADE;
        """)
        conn.commit()
        cur.close()
