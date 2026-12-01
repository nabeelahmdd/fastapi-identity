"""Run outside the source tree with an independently installed wheel."""

import importlib
import os
from pathlib import Path

from fastapi.testclient import TestClient

import fastapi_identity


def main() -> None:
    location = Path(fastapi_identity.__file__).resolve()
    assert "site-packages" in location.parts, location
    mode = os.environ["IDENTITY_SMOKE_MODE"]
    module = importlib.import_module(f"{mode}_app")
    with TestClient(module.app) as client:
        schema = client.get("/openapi.json").json()
        routes = schema["paths"]
        assert "/api/v1/auth/refresh" in routes
        if mode == "password":
            assert "/api/v1/auth/login" in routes
            assert "/api/v1/auth/register" in routes
            assert "/api/v1/auth/email-otp/register/request" not in routes
        else:
            assert "/api/v1/auth/login" not in routes
            assert "/api/v1/auth/register" not in routes
            assert "/api/v1/auth/email-otp/register/request" in routes
            assert "/api/v1/auth/email-otp/register/verify" in routes
            assert "/api/v1/auth/email-otp/request" in routes


if __name__ == "__main__":
    main()
