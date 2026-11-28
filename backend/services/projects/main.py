import psycopg
from fastapi import HTTPException

from backend.common import create_app
from backend.database import get_connection


app = create_app("Projects service")


@app.get("/api/projects")
def read_projects():
    try:
        with get_connection() as connection:
            rows = connection.execute(
                """
                SELECT slug, category, title, description, technologies,
                       repository_url
                FROM projects
                ORDER BY display_order
                """
            ).fetchall()
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503,
            detail="The projects database is unavailable.",
        ) from error

    return [
        {
            "slug": row[0],
            "category": row[1],
            "title": row[2],
            "description": row[3],
            "technologies": row[4],
            "repository_url": row[5],
        }
        for row in rows
    ]
