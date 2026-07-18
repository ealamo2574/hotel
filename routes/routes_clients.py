"""routes_clients.py - Rutas de clientes."""

from typing import Any

from fastapi import APIRouter, Depends

from repositories.client_repository import get_client
from schemas.schemas import ClientOut
from auth.auth_jwt import get_admin_user

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.get("/listar", response_model=list[ClientOut])
async def listar_clientes(
    user: Any = Depends(get_admin_user),
    name: str | None = None,
    id_cliente: int | None = None,
    age: int | None = None,
):
    """Lista clientes. Solo accesible para administradores."""
    return [ClientOut(**c.__dict__) for c in get_client(name, id_cliente, age)]
