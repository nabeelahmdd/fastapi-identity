"""Console entry points for OTP delivery workers."""

import asyncio

from fastapi_identity.services import signup_otp_worker, sms_worker


def signup() -> None:
    asyncio.run(signup_otp_worker.run_worker())


def sms() -> None:
    asyncio.run(sms_worker.run_worker())
