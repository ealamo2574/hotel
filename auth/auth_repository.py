"""auth_repository.py - Acceso a datos de la tabla 'users'."""

from types import SimpleNamespace
from typing import Any

from database.pool import connection_context


def create_user(
    username: str, password_hash: str, role: str = "client"
) -> Any:
    with connection_context() as conn:
        cur = conn.cursor()
        default_email = f"{username}@default.com"
        cur.execute(
            """
            INSERT INTO users (username, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
            RETURNING id, username, email, password_hash, role
        """,
            (username, default_email, password_hash, role),
        )
        row = cur.fetchone()
        conn.commit()
        cur.close()

    return _row_to_user(row)


def _row_to_user(row: tuple | None) -> Any:
    if row is None:
        return None
    return SimpleNamespace(
        id=row[0],
        username=row[1],
        email=row[2],
        password=row[3],
        role=row[4],
    )


def get_user_by_username(username: str) -> Any:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, username, email, password_hash, role
            FROM users
            WHERE username = %s
        """,
            (username,),
        )
        row = cur.fetchone()
        cur.close()

    return _row_to_user(row)


def get_user_by_id(user_id: int) -> Any:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id, username, email, password_hash, role
            FROM users
            WHERE id = %s
        """,
            (user_id,),
        )
        row = cur.fetchone()
        cur.close()

    return _row_to_user(row)


def update_user_role(user_id: int, new_role: str) -> None:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute(
            "UPDATE users SET role = %s WHERE id = %s", (new_role, user_id)
        )
        conn.commit()
        cur.close()


def update_user_role_by_username(username: str, new_role: str) -> None:
    with connection_context() as conn:
        cur = conn.cursor()
        cur.execute(
            "UPDATE users SET role = %s WHERE username = %s",
            (new_role, username),
        )
        conn.commit()
        cur.close()
