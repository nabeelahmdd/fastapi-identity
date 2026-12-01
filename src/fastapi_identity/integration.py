"""Public host-application integration boundary."""

from fastapi import FastAPI, Request
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from starlette.responses import JSONResponse

from fastapi_identity.api.v1.routes import build_identity_router
from fastapi_identity.core.config import Settings, configure_settings, get_settings
from fastapi_identity.core.database import (
    configure_session_factory,
    get_engine,
    get_session_factory,
)
from fastapi_identity.core.db_base import Base
from fastapi_identity.features import AuthFeatureDisabled


def configure_identity(
    settings: Settings,
    *,
    session_factory: async_sessionmaker[AsyncSession] | None = None,
) -> None:
    """Configure one isolated identity deployment per Python process.

    Call before mounting routes or opening a database session. When supplied,
    the session factory belongs to the host and is not disposed by Identity.
    """
    if get_engine.cache_info().currsize or get_session_factory.cache_info().currsize:
        raise RuntimeError("Identity database already initialized")
    configure_settings(settings)
    if session_factory is not None:
        configure_session_factory(session_factory)


def mount_identity(app: FastAPI) -> None:
    """Mount the fixed /api/v1/auth routes, including cookie-compatible paths."""
    if getattr(app.state, "identity_mounted", False):
        raise RuntimeError("Identity already mounted on this application")
    Base.registry.configure()
    settings = get_settings()
    settings.validate_auth_runtime()

    @app.exception_handler(AuthFeatureDisabled)
    async def feature_disabled(
        _request: Request, _exc: AuthFeatureDisabled
    ) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": "Not Found"})

    app.include_router(build_identity_router(settings.auth), prefix="/api/v1")
    app.state.identity_mounted = True


async def close_identity() -> None:
    """Dispose only the package-owned engine during host shutdown."""
    get_session_factory.cache_clear()
    if get_engine.cache_info().currsize:
        await get_engine().dispose()
        get_engine.cache_clear()
