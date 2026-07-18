"""reserva_service.py - Logica de negocio de reservas."""

import logging
from datetime import date
from typing import Any

from models.room import Room
from models.reserva import Reserva
from repositories import client_repository, reserva, room_repository
from repositories.reserva import get_reserva, update_reserva_status
from exceptions.exceptions import (
    InvalidDatesError,
    RoomNotAvailableError,
    UnderAgePersonError,
    OverCapacityError,
    ReservationNotFoundError,
    InvalidReservationStateError,
)

logger = logging.getLogger("hotel_api.reservas")

VALID_TYPES = ["simple", "doble", "suite"]

allowed_transitions: dict[str, list[str]] = {
    "pending": ["active", "cancelled"],
    "active": ["finished"],
    "finished": [],
    "cancelled": [],
}


def _get_or_create_cliente(
    name: str, age: int, user: Any = None
) -> Any:
    if user:
        cliente = client_repository.get_client_by_user_id(user.id)
        if cliente:
            return cliente
        return client_repository.create_client(name, age, user_id=user.id)
    return client_repository.create_client(name, age)


def _check_ownership(reserva_obj: Any, user: Any) -> None:
    from fastapi import HTTPException

    if user.role == "admin":
        return
    if reserva_obj.user_id != user.id:
        raise HTTPException(
            status_code=403, detail="Esta reserva no te pertenece"
        )


def create_reserva(data: Any, user: Any = None) -> Reserva:
    if data.fecha_inicio >= data.fecha_fin:
        raise InvalidDatesError()
    if data.capacidad <= 0 or data.capacidad > 4:
        raise OverCapacityError()
    if data.tipo not in VALID_TYPES:
        raise ValueError("tipo invalido")
    if data.age < 18:
        raise UnderAgePersonError()

    user_info = f"user={user.username}" if user else "guest"
    logger.info(
        "Creando reserva: %s, %s-%s, %s",
        user_info,
        data.fecha_inicio,
        data.fecha_fin,
        data.tipo,
    )

    available_rooms = room_repository.get_available_rooms(
        fecha_inicio=data.fecha_inicio,
        fecha_fin=data.fecha_fin,
        capacidad=data.capacidad,
        room_type=data.tipo,
    )

    if not available_rooms:
        logger.warning("Sin habitaciones disponibles: %s", user_info)
        raise RoomNotAvailableError()

    room_id = getattr(data, "room_id", None)
    if room_id:
        selected_room = next(
            (r for r in available_rooms if r.id_habitacion == room_id), None
        )
        if not selected_room:
            raise RoomNotAvailableError()
    else:
        selected_room = available_rooms[0]

    cliente = _get_or_create_cliente(data.name, data.age, user)

    user_id = user.id if user else None

    nueva_reserva = reserva.create_reserva(
        cliente.id_cliente,
        selected_room.id_habitacion,
        data.fecha_inicio,
        data.fecha_fin,
        user_id=user_id,
    )
    logger.info(
        "Reserva creada: id=%s, status=%s",
        nueva_reserva.id_reserva,
        nueva_reserva.status,
    )
    return nueva_reserva


def _get_reserva_or_404(reserva_id: int) -> Any:
    reservas = get_reserva(id=reserva_id)
    if not reservas:
        raise ReservationNotFoundError()
    return reservas[0]


def cancel_reserva(reserva_id: int, user: Any) -> dict:
    reserva_obj = _get_reserva_or_404(reserva_id)
    _check_ownership(reserva_obj, user)

    if "cancelled" not in allowed_transitions[reserva_obj.status]:
        raise InvalidReservationStateError()

    update_reserva_status(reserva_id, "cancelled")
    logger.info("Reserva cancelada: id=%s por user=%s", reserva_id, user.username)
    return {"message": "Reserva cancelada correctamente"}


def check_in(reserva_id: int, user: Any) -> dict:
    reserva_obj = _get_reserva_or_404(reserva_id)
    _check_ownership(reserva_obj, user)

    today = date.today()

    if reserva_obj.fecha_inicio != today:
        raise InvalidReservationStateError()

    if "active" not in allowed_transitions[reserva_obj.status]:
        raise InvalidReservationStateError()

    update_reserva_status(reserva_id, "active")
    logger.info("Check-in: reserva=%s por user=%s", reserva_id, user.username)
    return {"message": "Check-in exitoso"}


def check_out(reserva_id: int, user: Any) -> dict:
    reserva_obj = _get_reserva_or_404(reserva_id)
    _check_ownership(reserva_obj, user)

    today = date.today()

    if reserva_obj.fecha_fin != today:
        raise InvalidReservationStateError()

    if "finished" not in allowed_transitions[reserva_obj.status]:
        raise InvalidReservationStateError()

    update_reserva_status(reserva_id, "finished")
    logger.info("Check-out: reserva=%s por user=%s", reserva_id, user.username)
    return {"message": "Check-out exitoso"}
