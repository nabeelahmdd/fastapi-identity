"""Install the wheel, configure email/password, mount on a host app."""

from fastapi import FastAPI

from fastapi_identity import mount_identity

app = FastAPI(title="Password application")
mount_identity(app)
