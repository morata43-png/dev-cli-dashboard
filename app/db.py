"""Database setup with SQLModel + aiosqlite."""

from __future__ import annotations

import aiosqlite
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    """Registered user."""

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    created_at: str = Field(default="")
    plan: str = Field(default="free")  # free, pro, team
    api_key: str | None = Field(default=None)


class Download(SQLModel, table=True):
    """Track product downloads for analytics."""

    id: int | None = Field(default=None, primary_key=True)
    product_id: str = Field(index=True)
    version: str = Field(default="")
    user_email: str = Field(default="", index=True)
    timestamp: str = Field(default="")


class EmailSignup(SQLModel, table=True):
    """Email signups for launch notifications."""

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    product: str = Field(default="all")  # all, or specific
    source: str = Field(default="")
    confirmed: bool = Field(default=False)


# Async engine
_engine = None
_session_factory = None


def get_engine():
    global _engine, _session_factory
    if _engine is None:
        from app.config import settings

        _engine = create_async_engine(
            settings.database_url.replace("sqlite:///", "sqlite+aiosqlite:///"),
            echo=False,
        )
        _session_factory = lambda: AsyncSession(_engine)
    return _engine


async def init_db():
    """Initialize the database tables."""
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


async def get_session() -> AsyncSession:
    """Get a database session."""
    factory = get_session_factory()
    async with factory() as session:
        yield session


def get_session_factory():
    global _session_factory
    if _session_factory is None:
        get_engine()
    return _session_factory
