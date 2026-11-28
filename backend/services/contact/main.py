import re

import psycopg
from fastapi import HTTPException
from pydantic import BaseModel, Field

from backend.common import create_app
from backend.database import get_connection


app = create_app("Contact service")


class ContactMessage(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=3, max_length=254)
    subject: str = Field(min_length=1, max_length=200)
    message: str = Field(min_length=1, max_length=5000)


@app.post("/api/contact", status_code=201)
def create_contact_message(contact: ContactMessage):
    name = contact.name.strip()
    email = contact.email.strip()
    subject = contact.subject.strip()
    message = contact.message.strip()

    if not name or not subject or not message:
        raise HTTPException(
            status_code=422,
            detail="Name, subject, and message must not be blank.",
        )
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise HTTPException(status_code=422, detail="Enter a valid email address.")

    try:
        with get_connection() as connection:
            saved_message = connection.execute(
                """
                INSERT INTO contact_messages (name, email, subject, message)
                VALUES (%s, %s, %s, %s)
                RETURNING id
                """,
                (name, email, subject, message),
            ).fetchone()
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503,
            detail="The contact database is unavailable.",
        ) from error

    return {"id": saved_message[0], "saved": True}
