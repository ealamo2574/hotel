from datetime import date

from database.pool import connection_context
from models.room import Room


def create_room(numero: int, capacidad: int, tipo: str) -> None:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO habitacion (numero, capacidad, tipo)
            VALUES (%s, %s, %s)
        """, (numero, capacidad, tipo))
        conn.commit()
        cur.close()


def get_rooms(
    room_type: str | None = None,
    capacidad: int | None = None,
) -> list[Room]:
    with connection_context() as conn:
        cur = conn.cursor()
        query = "SELECT * FROM habitacion WHERE 1=1"
        params: list = []
        if room_type is not None:
            query += " AND tipo = %s"
            params.append(room_type)
        if capacidad is not None:
            query += " AND capacidad >= %s"
            params.append(capacidad)

        cur.execute(query, tuple(params))
        rows = cur.fetchall()
        cur.close()

    return Room.from_db_rows(rows)


def get_available_rooms(
    fecha_inicio: date,
    fecha_fin: date,
    room_type: str | None = None,
    capacidad: int | None = None,
) -> list[Room]:
    if fecha_inicio >= fecha_fin:
        return []

    with connection_context() as conn:
        cur = conn.cursor()
        query = """
            SELECT *
            FROM habitacion h
            WHERE NOT EXISTS (
                SELECT 1
                FROM reserva r
                WHERE r.id_habitacion = h.id_habitacion
                  AND r.fecha_inicio < %s
                  AND r.fecha_fin > %s
                  AND r.status != 'cancelled'
            )
        """
        params: list = [fecha_fin, fecha_inicio]

        if room_type is not None:
            query += " AND h.tipo = %s"
            params.append(room_type)
        if capacidad is not None:
            query += " AND h.capacidad >= %s"
            params.append(capacidad)

        cur.execute(query, tuple(params))
        rows = cur.fetchall()
        cur.close()

    return Room.from_db_rows(rows)
