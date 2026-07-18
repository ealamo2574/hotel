"""
handler_exceptions.py - Manejadores globales de excepciones FastAPI

Proposito:
  Registrar handlers personalizados para que la API devuelva
  respuestas JSON consistentes en lugar de tracebacks.

Incluye:
  - Excepciones de negocio (RoomNotAvailable, UnderAge, etc.)
  - Handler generico 500 para evitar filtrar informacion sensible
"""

from exceptions.exceptions import (
    RoomNotAvailableError, UnderAgePersonError, OverCapacityError,
    InvalidDatesError, ReservationNotFoundError,
    ReservationAlreadyCancelledError, InvalidReservationStateError
)
from fastapi.responses import JSONResponse
from main import app
from fastapi import Request


# ============================================================================
# Handlers de errores de negocio
# ============================================================================

@app.exception_handler(RoomNotAvailableError)
async def room_not_available_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={'detail': 'No hay habitaciones disponibles'}
    )


@app.exception_handler(UnderAgePersonError)
async def under_age_handler(request, exc):
    return JSONResponse(
        status_code=403,
        content={'detail': 'No estan permitidos menores de edad'}
    )


@app.exception_handler(OverCapacityError)
async def over_capacity_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={'detail': 'No hay habitaciones con esa capacidad'}
    )


@app.exception_handler(InvalidDatesError)
async def invalid_dates_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={'detail': 'Fechas en formato incorrecto o fecha de inicio mayor que fecha fin'}
    )


@app.exception_handler(ReservationNotFoundError)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"detail": "Reserva no encontrada"}
    )


@app.exception_handler(ReservationAlreadyCancelledError)
async def already_cancelled_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={"detail": "La reserva ya esta cancelada"}
    )


@app.exception_handler(InvalidReservationStateError)
async def invalid_cancel_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={'detail': 'Accion invalida revise las fechas o el estado de la reserva'}
    )


# ============================================================================
# Handler global 500 — captura cualquier error inesperado
# ============================================================================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Handler generico para errores 500 no controlados.
    En produccion, NO devuelve el detalle del error para evitar
    filtrar informacion sensible (tracebacks, variables, etc.).
    """
    return JSONResponse(
        status_code=500,
        content={"detail": "Error interno del servidor"}
    )
