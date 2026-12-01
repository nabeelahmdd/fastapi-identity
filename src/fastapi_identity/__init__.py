"""Public FastAPI Identity package API."""

from fastapi_identity.api.v1.permissions import permission_required
from fastapi_identity.core.config import AuthFeatures, Settings
from fastapi_identity.integration import (
    close_identity,
    configure_identity,
    mount_identity,
)

__all__ = [
    "AuthFeatures",
    "Settings",
    "close_identity",
    "configure_identity",
    "mount_identity",
    "permission_required",
]
