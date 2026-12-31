from collections.abc import AsyncGenerator
import pytest_asyncio
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
)
from app.core.config import get_settings
from app.db import models  # noqa: F401
from app.db.base import Base

settings = get_settings()


@pytest_asyncio.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    test_url = settings.test_database_url

    if test_url.database != "felinity_test":
        raise RuntimeError("Invalid testing database")

    engine = create_async_engine(test_url)

    try:
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

        async with engine.connect() as connection:
            transaction = await connection.begin()

            try:
                async with AsyncSession(
                    bind=connection,
                    expire_on_commit=False,
                    join_transaction_mode="create_savepoint",
                ) as session:
                    yield session
            finally:
                await transaction.rollback()

    finally:
        await engine.dispose()