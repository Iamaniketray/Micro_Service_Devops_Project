from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import initialize_database


@asynccontextmanager
async def database_lifespan(app: FastAPI):
    initialize_database()
    yield


def create_app(title: str) -> FastAPI:
    app = FastAPI(title=title, lifespan=database_lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5500",
            "http://127.0.0.1:5500",
        ],
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )
    return app
