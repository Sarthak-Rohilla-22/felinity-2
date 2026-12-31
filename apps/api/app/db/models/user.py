from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

    username: Mapped[str] = mapped_column(String(30), unique=True)

    email: Mapped[str] = mapped_column(String(254), unique=True)

    password_hash: Mapped[str | None] = mapped_column(Text)

    display_name: Mapped[str] = mapped_column(String(80))

    bio: Mapped[str | None] = mapped_column(Text)

    avatar_key: Mapped[str | None] = mapped_column(Text)

    role: Mapped[str] = mapped_column(String(20), default="user")

    email_verified_at: Mapped[datetime | None] = mapped_column(JSONB, default=dict)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
