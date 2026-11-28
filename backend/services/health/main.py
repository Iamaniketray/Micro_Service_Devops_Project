import psycopg
from fastapi import HTTPException

from backend.common import create_app
from backend.database import get_connection


app = create_app("Health service")


@app.get("/health")
def check_health():
    try:
        with get_connection() as connection:
            connection.execute("SELECT 1")
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503,
            detail="The health service cannot connect to PostgreSQL.",
        ) from error

    return {"status": "ok", "database": "connected"}
