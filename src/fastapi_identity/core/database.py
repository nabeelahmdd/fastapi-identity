"""Async database engine, session factory, and FastAPI dependency."""

from collections.abc import AsyncIterator
from functools import lru_cache

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from fastapi_identity.core.config import get_settings


@lru_cache
def get_engine() -> AsyncEngine:
    """Return the application's shared async database engine."""
    return create_async_engine(
        get_settings().database_url,
        pool_pre_ping=True,
    )


_configured_factory: async_sessionmaker[AsyncSession] | None = None


def configure_session_factory(factory: async_sessionmaker[AsyncSession]) -> None:
    """Use a host-owned factory, before initializing Identity."""
    global _configured_factory
    if _configured_factory is not None or get_session_factory.cache_info().currsize:
        raise RuntimeError("Identity session factory already initialized")
    if get_engine.cache_info().currsize:
        raise RuntimeError("Identity engine already initialized")
    _configured_factory = factory


@lru_cache
def get_session_factory() -> async_sessionmaker[AsyncSession]:
    """Return the factory used to create independent sessions."""
    if _configured_factory is not None:
        return _configured_factory
    return async_sessionmaker(
        bind=get_engine(),
        expire_on_commit=False,
    )


async def get_db_session() -> AsyncIterator[AsyncSession]:
    """Provide one managed database session to a request."""
    async with get_session_factory()() as session:
        yield session
