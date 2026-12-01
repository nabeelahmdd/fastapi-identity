"""Separate OTP-only host application, configured via environment flags."""

from fastapi import FastAPI

from fastapi_identity import mount_identity

app = FastAPI(title="OTP application")
mount_identity(app)
