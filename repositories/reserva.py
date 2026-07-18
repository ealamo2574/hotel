from datetime import date

from database.pool import connection_context
from models.reserva import Reserva


def create_reserva(
    id_cliente: int,
    id_habitacion: int,
    fecha_inicio: date,
    fecha_fin: date,
    user_id: int | None = None,
) -> Reserva:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO reserva (id_cliente, id_habitacion, fecha_inicio, fecha_fin, status, user_id)
            VALUES (%s, %s, %s, %s, 'pending', %s)
            RETURNING id_reserva, id_cliente, id_habitacion, fecha_inicio, fecha_fin, status, user_id
        """, (id_cliente, id_habitacion, fecha_inicio, fecha_fin, user_id))
        row = cur.fetchone()
        conn.commit()
        cur.close()

    return Reserva.from_db_row(row)


def get_reserva(
    id: int | None = None,
    id_cliente: int | None = None,
    id_habitacion: int | None = None,
    fecha_inicio: date | None = None,
    fecha_fin: date | None = None,
    user_id: int | None = None,
) -> list[Reserva]:
    with connection_context() as conn:
        cur = conn.cursor()
        query = """SELECT id_reserva, id_cliente, id_habitacion, fecha_inicio, fecha_fin, status, user_id
                   FROM reserva WHERE 1=1"""
        params: list = []

        if id is not None:
            query += " AND id_reserva = %s"
            params.append(id)
        if id_cliente is not None:
            query += " AND id_cliente = %s"
            params.append(id_cliente)
        if id_habitacion is not None:
            query += " AND id_habitacion = %s"
            params.append(id_habitacion)
        if fecha_inicio is not None:
            query += " AND fecha_inicio = %s"
            params.append(fecha_inicio)
        if fecha_fin is not None:
            query += " AND fecha_fin = %s"
            params.append(fecha_fin)
        if user_id is not None:
            query += " AND user_id = %s"
            params.append(user_id)

        query += " ORDER BY id_reserva DESC"

        cur.execute(query, tuple(params))
        rows = cur.fetchall()
        cur.close()

    return Reserva.from_db_rows(rows)


def update_reserva_status(reserva_id: int, status: str) -> None:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute("""
            UPDATE reserva
            SET status = %s
            WHERE id_reserva = %s
        """, (status, reserva_id))
        conn.commit()
        cur.close()
