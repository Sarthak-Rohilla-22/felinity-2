import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import get_settings
from app.core.logging import configure_logging
from app.core.middleware import RequestIDMiddleware
from app.db.session import DBSession, engine

logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    settings = get_settings()

    configure_logging(settings.log_level)

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["X-Request-ID"],
    )

    app.add_middleware(RequestIDMiddleware)

    @app.get("/health", tags=["System"])
    async def health_check() -> dict[str, str]:
        return {
            "status": "ok",
            "service": settings.app_name,
            "version": settings.app_version,
        }

    @app.get("/ready", tags=["System"])
    async def readiness_check(db: DBSession):
        try:
            await db.execute(text("SELECT 1"))

            return {"status": "ready", "database": "connected"}
        except (SQLAlchemyError, OSError):
            logger.exception("Database Connection Failed :(")

            raise HTTPException(status_code=503, detail="Database Unavailable")

    return app


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

    await engine.dispose()


app = create_app()
