from datetime import date
from typing import Optional
from pydantic import BaseModel


class UserRegister(BaseModel):
    name: str
    password: str


class UserLogin(BaseModel):
    name: str
    password: str


class ClientCreate(BaseModel):
    name: str
    age: int


class ClientOut(BaseModel):
    id_cliente: int
    name: str
    age: int
    user_id: Optional[int] = None


class ReserveOut(BaseModel):
    id_cliente: int
    id_habitacion: int
    id_reserva: int
    fecha_inicio: date
    fecha_fin: date
    status: str
    user_id: Optional[int] = None


class ReservaCreate(BaseModel):
    name: str
    age: int
    fecha_inicio: date
    fecha_fin: date
    capacidad: int
    tipo: str
    room_id: Optional[int] = None


class RoomOut(BaseModel):
    id_habitacion: int
    tipo: str
    numero: int
    capacidad: int
