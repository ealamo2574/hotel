from dataclasses import dataclass


@dataclass
class Room:
    id_habitacion: int
    numero: int
    capacidad: int
    tipo: str

    @classmethod
    def from_db_row(cls, row: tuple) -> "Room":
        return cls(*row)

    @classmethod
    def from_db_rows(cls, rows: list[tuple]) -> list["Room"]:
        return [cls(*row) for row in rows]
