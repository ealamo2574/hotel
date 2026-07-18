"""routes_rooms.py - Rutas de habitaciones."""

from datetime import date

from fastapi import APIRouter, HTTPException

from repositories.room_repository import get_available_rooms
from schemas.schemas import RoomOut

router = APIRouter(prefix="/rooms", tags=["Rooms"])


@router.get("/available", response_model=list[RoomOut])
async def show_available_rooms(
    entrada: date,
    salida: date,
    tipo: str | None = None,
    capacidad: int | None = None,
):
    """Muestra habitaciones disponibles. Acceso publico (invitados incluidos)."""
    if entrada >= salida:
        raise HTTPException(
            status_code=400,
            detail="La fecha de entrada debe ser anterior a la fecha de salida",
        )
    disponibles = get_available_rooms(entrada, salida, tipo, capacidad)
    return [RoomOut(**room.__dict__) for room in disponibles]
