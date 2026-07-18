from dataclasses import dataclass


@dataclass
class Client:
    id_cliente: int
    nombre: str
    edad: int
    user_id: int | None = None

    @classmethod
    def from_db_row(cls, row: tuple) -> "Client":
        return cls(*row)

    @classmethod
    def from_db_rows(cls, rows: list[tuple]) -> list["Client"]:
        return [cls(*row) for row in rows]
