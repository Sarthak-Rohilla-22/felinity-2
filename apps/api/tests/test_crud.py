import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from app.db.models import Cat, User

@pytest.mark.asyncio
async def test_create_user(db_session: AsyncSession):
    user = User(
        username="testuser",
        email="test@example.com",
        display_name="Test User"
    )

    db_session.add(user)

    await db_session.commit()

    result = await db_session.execute(
        select(User).where(User.username == "testuser")
    )

    saved_user = result.scalar_one()

    assert saved_user.id is not None
    assert saved_user.email == "test@example.com"
    assert saved_user.role == "user"

@pytest.mark.asyncio
async def test_duplicate_username(db_session: AsyncSession):
    first = User(
        username="duplicate",
        email="first@example.com",
        display_name="First User",
    )

    second = User(
        username="duplicate",
        email="second@example.com",
        display_name="Second User",
    )

    db_session.add(first)

    await db_session.flush()

    db_session.add(second)

    with pytest.raises(IntegrityError):
        await db_session.flush()

    await db_session.rollback()
