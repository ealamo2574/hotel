import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.logging import setup_logging
from database.pool import close_all
from routes.routes_health import router as health_router
from routes.routes_rooms import router as rooms_router
from routes.routes_reservas import router as reservas_router
from routes.routes_clients import router as clients_router
from auth.auth_router import router as auth_router

setup_logging()
logger = logging.getLogger("hotel_api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Iniciando hotel API...")
    yield
    logger.info("Apagando hotel API...")
    close_all()


app = FastAPI(
    title="Hotel Booking API",
    description="API de gestion de reservas hoteleras con autenticacion JWT y control de roles.",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(rooms_router)
app.include_router(reservas_router)
app.include_router(clients_router)
app.include_router(auth_router)

from handler import handler_exceptions
from auth import auth_handlers

logger.info("Routers y handlers registrados correctamente")