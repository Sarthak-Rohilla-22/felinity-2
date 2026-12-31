import pytest
from sqlalchemy import inspect

from app.db import models  # noqa: F401
from app.db.base import Base
from app.db.session import engine


@pytest.mark.asyncio
async def test_database_tables():
    try:
        async with engine.connect() as connection:
            tables = await connection.run_sync(
                lambda conn: inspect(conn).get_table_names()
            )

            expected_tables = {
                "users",
                "sessions",
                "cats",
                "posts",
                "post_images",
                "comments",
                "likes",
                "follows",
                "favourites",
                "reports",
                "outbox",
            }

            assert expected_tables.issubset(set(tables))
            assert expected_tables == set(Base.metadata.tables)

    finally:
        await engine.dispose()
