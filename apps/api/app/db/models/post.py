from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    author_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
    )

    cat_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("cats.id", ondelete="SET NULL"),
        index=True,
    )

    content: Mapped[str] = mapped_column(Text)

    status: Mapped[str] = mapped_column(
        String(20),
        default="published",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        index=True,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class PostImage(Base):
    __tablename__ = "post_images"

    __table_args__ = (
        CheckConstraint("size_bytes > 0"),
        CheckConstraint("width > 0"),
        CheckConstraint("height > 0"),
        CheckConstraint("position >= 0"),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4,
    )

    post_id: Mapped[UUID] = mapped_column(
        ForeignKey("posts.id", ondelete="CASCADE"),
        index=True,
    )

    object_key: Mapped[str] = mapped_column(
        Text,
        unique=True,
    )

    mime_type: Mapped[str] = mapped_column(String(100))

    size_bytes: Mapped[int] = mapped_column(BigInteger)

    width: Mapped[int] = mapped_column(Integer)

    height: Mapped[int] = mapped_column(Integer)

    alt_text: Mapped[str | None] = mapped_column(Text)

    alt_text_source: Mapped[str | None] = mapped_column(String(20))

    position: Mapped[int] = mapped_column(default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
