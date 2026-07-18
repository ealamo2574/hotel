"""routes_health.py - Health check endpoint para Docker y monitoring."""

from fastapi import APIRouter
from database.pool import connection_context

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health_check():
    """Health check. Verifica que la base de datos responde."""
    try:
        with connection_context() as conn:
            cur = conn.cursor()
            cur.execute("SELECT 1")
            cur.close()
        return {"status": "healthy", "database": "connected"}
    except Exception:
        return {"status": "unhealthy", "database": "disconnected"}
