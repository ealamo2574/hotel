"""auth_service.py - Logica de negocio de autenticacion."""

from typing import Any

from fastapi import HTTPException

from auth.auth_repository import (
    get_user_by_username,
    create_user,
    update_user_role,
    get_user_by_id,
)
from auth.auth_security import hash_password, verify_password
from auth.auth_exceptions import UserNotFoundError, InvalidCredentialsError
from auth.auth_jwt import create_access_token
from repositories.client_repository import create_client as create_cliente_repo


def register(data: Any) -> dict:
    """Registra un nuevo usuario, crea su perfil de cliente y devuelve JWT."""
    existing = get_user_by_username(data.name)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="El nombre de usuario ya esta registrado",
        )

    hashed = hash_password(data.password)
    user = create_user(data.name, hashed)

    create_cliente_repo(data.name, 0, user_id=user.id)

    token = create_access_token({"sub": data.name, "role": "client"})

    return {
        "message": "Usuario registrado exitosamente",
        "access_token": token,
        "token_type": "bearer",
        "user": {"username": data.name, "role": "client"},
    }


def login(data: Any) -> dict:
    """Autentica a un usuario y devuelve un token JWT."""
    user = get_user_by_username(data.name)

    if not user:
        raise UserNotFoundError()

    if not verify_password(data.password, user.password):
        raise InvalidCredentialsError()

    token = create_access_token({"sub": user.username, "role": user.role})

    return {
        "message": "login ok",
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
        },
    }


def make_admin(target_user_id: int) -> dict:
    """Promueve un usuario a administrador. Solo llamado por otro admin."""
    user = get_user_by_id(target_user_id)
    if not user:
        raise UserNotFoundError()

    update_user_role(target_user_id, "admin")
    return {"message": f"Usuario '{user.username}' ahora es administrador"}
