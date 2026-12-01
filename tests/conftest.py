"""Shared SQLAlchemy initialization for the FastAPI Identity test suite."""

import fastapi_identity.models  # noqa: F401
from fastapi_identity.core.db_base import Base

# Import and validate the current ORM model graph before any tests execute.
Base.registry.configure()
