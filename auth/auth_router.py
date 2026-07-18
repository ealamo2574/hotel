"""auth_router.py - Rutas de autenticacion."""

from typing import Any

from fastapi import APIRouter, Depends

from .auth_service import register, login, make_admin
from .auth_jwt import get_current_user, get_admin_user
from schemas.schemas import UserLogin, UserRegister

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
async def register_user(data: UserRegister):
    """Registra un nuevo usuario. Crea su perfil de cliente automaticamente."""
    return register(data)


@router.post("/login")
async def login_user(data: UserLogin):
    """Inicia sesion con credenciales existentes. Retorna JWT."""
    return login(data)


@router.get("/me")
async def get_me(user: Any = Depends(get_current_user)):
    """Devuelve los datos del usuario autenticado (requiere token)."""
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role,
    }


@router.post("/make-admin")
async def promote_to_admin(
    target_user_id: int,
    admin: Any = Depends(get_admin_user),
):
    """Promueve a un usuario a administrador. Solo un admin puede ejecutar esta accion."""
    return make_admin(target_user_id)
