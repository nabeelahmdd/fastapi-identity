"""FastAPI Identity FastAPI application factory and lifecycle management."""

import logging
import uuid
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from starlette.responses import Response

from fastapi_identity.core.config import get_settings
from fastapi_identity.health import router as health_router
from fastapi_identity.integration import close_identity, mount_identity


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    yield

    await close_identity()


def create_app() -> FastAPI:
    settings = get_settings()
    settings.validate_auth_runtime()
    logging.basicConfig(level=getattr(logging, settings.log_level))

    app = FastAPI(
        title="FastAPI Identity API",
        version="0.1.0a1",
        lifespan=lifespan,
        docs_url=("/docs" if settings.app_env in ("local", "test") else None),
        redoc_url=None,
    )

    @app.middleware("http")
    async def request_id_middleware(
        request: Request,
        call_next: Callable[
            [Request],
            Awaitable[Response],
        ],
    ) -> Response:
        correlation_id = str(uuid.uuid4())
        request.state.request_id = correlation_id
        response = await call_next(request)
        response.headers["X-Request-ID"] = correlation_id
        return response

    app.include_router(health_router, prefix="/api/v1")

    mount_identity(app)
    return app


app = create_app()
