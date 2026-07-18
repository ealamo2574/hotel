"""routes_reservas.py - Rutas de reservas."""

from typing import Any

from fastapi import APIRouter, Depends

from services.reserva_service import (
    create_reserva, cancel_reserva, check_in, check_out,
)
from repositories.reserva import get_reserva
from schemas.schemas import ReservaCreate, ReserveOut
from auth.auth_jwt import get_current_user, get_optional_user

router = APIRouter(prefix="/reservas", tags=["Reservas"])


@router.post("/", response_model=ReserveOut)
async def create_reserva_route(
    data: ReservaCreate,
    user: Any = Depends(get_optional_user),
):
    return create_reserva(data, user)


@router.get("/list", response_model=list[ReserveOut])
async def list_reserve(user: Any = Depends(get_current_user)):
    if user.role == "admin":
        reservas = get_reserva()
    else:
        reservas = get_reserva(user_id=user.id)
    return [ReserveOut(**r.__dict__) for r in reservas]


@router.patch("/{reserva_id}/cancel")
async def cancel(reserva_id: int, user: Any = Depends(get_current_user)):
    return cancel_reserva(reserva_id, user)


@router.patch("/{reserva_id}/check_in")
async def check_in_reserva(reserva_id: int, user: Any = Depends(get_current_user)):
    return check_in(reserva_id, user)


@router.patch("/{reserva_id}/check_out")
async def check_out_reserva(reserva_id: int, user: Any = Depends(get_current_user)):
    return check_out(reserva_id, user)
