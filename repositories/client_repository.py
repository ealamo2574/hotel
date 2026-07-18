from database.pool import connection_context
from models.client import Client


def create_client(
    name: str, age: int, user_id: int | None = None
) -> Client:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO cliente (nombre, edad, user_id)
            VALUES (%s, %s, %s)
            RETURNING id_cliente, nombre, edad, user_id
        """, (name, age, user_id))
        row = cur.fetchone()
        conn.commit()
        cur.close()

    return Client.from_db_row(row)


def get_client_by_user_id(user_id: int) -> Client | None:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT id_cliente, nombre, edad, user_id
            FROM cliente
            WHERE user_id = %s
        """, (user_id,))
        row = cur.fetchone()
        cur.close()

    return Client.from_db_row(row) if row else None


def get_client(
    name: str | None = None,
    id: int | None = None,
    age: int | None = None,
) -> list[Client]:
    with connection_context() as conn:
        cur = conn.cursor()
        query = "SELECT id_cliente, nombre, edad, user_id FROM cliente WHERE 1=1"
        params: list = []

        if name is not None:
            query += " AND nombre = %s"
            params.append(name)
        if age is not None:
            query += " AND edad = %s"
            params.append(age)
        if id is not None:
            query += " AND id_cliente = %s"
            params.append(id)

        cur.execute(query, tuple(params))
        rows = cur.fetchall()
        cur.close()

    return Client.from_db_rows(rows)
