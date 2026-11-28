import psycopg
from fastapi import HTTPException

from backend.common import create_app
from backend.database import get_connection


app = create_app("Profile service")


@app.get("/api/profile")
def read_profile():
    try:
        with get_connection() as connection:
            profile = connection.execute(
                """
                SELECT name, role, location, summary
                FROM profile
                WHERE id = 1
                """
            ).fetchone()
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503,
            detail="The profile database is unavailable.",
        ) from error

    if profile is None:
        raise HTTPException(status_code=404, detail="Profile not found.")

    return {
        "name": profile[0],
        "role": profile[1],
        "location": profile[2],
        "summary": profile[3],
    }
