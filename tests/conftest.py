import os
import pytest
from fastapi.testclient import TestClient

from database.pool import configure_pool, close_all
from database.schema import run_schema, run_seed
from database.cleanup import truncate_all


def _configure_test_db():
    """Configura el pool para usar la base de datos de test."""
    configure_pool(
        dbname=os.getenv("DB_NAME", "hotel_test"),
        port=int(os.getenv("DB_PORT", "5432")),
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "ealamo"),
    )


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    """Configura la BD de test: esquema + datos semilla (una vez por sesion)."""
    _configure_test_db()
    truncate_all()
    run_schema()
    run_seed()
    yield
    close_all()


@pytest.fixture(autouse=True)
def cleanup_db():
    """Limpia la BD antes de cada test para evitar efectos colaterales."""
    truncate_all()
    run_seed()
    yield


@pytest.fixture
def app():
    """Crea la aplicacion FastAPI para cada test."""
    from main import app
    return app


@pytest.fixture
def client(app):
    """Cliente HTTP de prueba."""
    with TestClient(app) as c:
        yield c


@pytest.fixture
def user_data():
    return {"name": "testuser", "password": "TestPass123!"}


@pytest.fixture
def admin_data():
    return {"name": "admin", "password": "AdminPass123!"}


@pytest.fixture
def registered_user(client, user_data):
    """Registra un usuario y devuelve sus datos + token."""
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 200
    data = response.json()
    return {
        "username": user_data["name"],
        "password": user_data["password"],
        "token": data["access_token"],
        "token_type": data["token_type"],
        "user": data["user"],
    }


@pytest.fixture
def registered_admin(client, admin_data):
    """Registra un usuario, luego lo promueve a admin directamente en BD."""
    response = client.post("/auth/register", json=admin_data)
    assert response.status_code == 200
    from auth.auth_repository import update_user_role_by_username
    update_user_role_by_username(admin_data["name"], "admin")
    response = client.post("/auth/login", json=admin_data)
    data = response.json()
    return {
        "username": admin_data["name"],
        "password": admin_data["password"],
        "token": data["access_token"],
        "token_type": data["token_type"],
        "user": data["user"],
    }


@pytest.fixture
def auth_headers(registered_user):
    """Headers de autenticacion para un usuario normal."""
    return {"Authorization": f"Bearer {registered_user['token']}"}


@pytest.fixture
def admin_headers(registered_admin):
    """Headers de autenticacion para un administrador."""
    return {"Authorization": f"Bearer {registered_admin['token']}"}


@pytest.fixture
def sample_reservation():
    return {
        "name": "Juan Garcia",
        "age": 30,
        "fecha_inicio": "2026-08-01",
        "fecha_fin": "2026-08-05",
        "capacidad": 2,
        "tipo": "doble",
    }
