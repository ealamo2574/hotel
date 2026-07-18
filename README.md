# Hotel Booking API

API REST para gestion de reservas hoteleras con autenticacion JWT,
control de roles (admin/cliente/invitado) y maquina de estados.

## Tecnologias

- **FastAPI** - Framework web async
- **PostgreSQL** - Base de datos relacional
- **JWT** - Autenticacion stateless (python-jose + bcrypt)
- **Docker** - Contenedorizacion
- **Pytest** - Tests de integracion

## Arquitectura

```
Routes (HTTP) → Services (Logica) → Repositories (Datos) → PostgreSQL
```

- **Layered Architecture**: Separacion clara en capas
- **JWT 3 niveles**: `get_current_user`, `get_admin_user`, `get_optional_user`
- **State Machine**: `pending → active → finished` con validacion de transiciones
- **Guest Mode**: Reservas sin registro (invitados) o vinculadas a cuenta
- **Connection Pooling**: Reutilizacion de conexiones PostgreSQL

## Instalacion

### Local

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configurar .env (ver .env.example)
cp .env.example .env

# Ejecutar
uvicorn main:app --reload
```

### Docker

```bash
docker compose up --build
```

## Tests

```bash
# Crear base de datos de test
python scripts/create_test_db.py

# Ejecutar tests
$env:DB_NAME="hotel_test"; pytest tests/ -v
```

## Endpoints

| Metodo | Ruta | Auth | Descripcion |
|--------|------|------|-------------|
| GET | `/health` | - | Health check |
| GET | `/rooms/available` | - | Habitaciones disponibles |
| POST | `/reservas/` | Opcional | Crear reserva (invitado o auth) |
| GET | `/reservas/list` | Requerido | Listar reservas (admin: todas, user: suyas) |
| PATCH | `/reservas/{id}/cancel` | Requerido | Cancelar reserva |
| PATCH | `/reservas/{id}/check_in` | Requerido | Check-in |
| PATCH | `/reservas/{id}/check_out` | Requerido | Check-out |
| POST | `/auth/register` | - | Registro |
| POST | `/auth/login` | - | Login |
| GET | `/auth/me` | Requerido | Perfil |
| POST | `/auth/make-admin` | Admin | Promover a admin |
| GET | `/clientes/listar` | Admin | Listar clientes |

## Variables de Entorno

| Variable | Default | Descripcion |
|----------|---------|-------------|
| `DB_NAME` | `hotel_database` | Nombre BD |
| `DB_HOST` | `localhost` | Host BD |
| `DB_PORT` | `5432` | Puerto BD |
| `DB_USER` | `postgres` | Usuario BD |
| `DB_PASSWORD` | - | Password BD |
| `SECRET_KEY` | - | Clave JWT |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `60` | Expirar token |

## Decisiones Tecnicas

- **Raw SQL vs ORM**: SQL directo con psycopg2 para control total de queries.
  Las consultas son parametrizadas (sql injection safe).
- **Pool de conexiones**: `SimpleConnectionPool` con 2-10 conexiones reutilizables.
- **Excepciones de dominio**: Cada error de negocio tiene su propia excepcion
  con handler global para respuestas JSON consistentes.
- **Mode invitado**: Reservas sin autenticacion para UX, con opcion de
  vincular a cuenta despues.

## Roadmap

- [x] CRUD reservas + auth JWT
- [x] Docker + Docker Compose
- [x] Tests (26 tests)
- [x] Health check + logging
- [x] Type hints + async routes
- [ ] Paginacion en listados
- [ ] Migraciones con Alembic
- [ ] CI/CD con GitHub Actions
- [ ] Cache con Redis
