from dataclasses import dataclass
from datetime import date


@dataclass
class Reserva:
    id_reserva: int
    id_cliente: int
    id_habitacion: int
    fecha_inicio: date
    fecha_fin: date
    status: str
    user_id: int | None = None

    @classmethod
    def from_db_row(cls, row: tuple) -> "Reserva":
        return cls(*row)

    @classmethod
    def from_db_rows(cls, rows: list[tuple]) -> list["Reserva"]:
        return [cls(*row) for row in rows]
