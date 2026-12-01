"""Public ORM models from the Identity module."""

from fastapi_identity.models.auth_session import AuthSession
from fastapi_identity.models.email_otp import EmailOTPChallenge
from fastapi_identity.models.mobile_otp import MobileOTPChallenge
from fastapi_identity.models.one_time_token import OneTimeToken
from fastapi_identity.models.rate_bucket import AuthRateBucket
from fastapi_identity.models.rbac import (
    Permission,
    RBACAuditEvent,
    Role,
    RolePermission,
    UserRole,
)
from fastapi_identity.models.refresh_credential import (
    RefreshCredential,
)
from fastapi_identity.models.signup_otp import SignupOTPChallenge
from fastapi_identity.models.social import OAuthTransaction, SocialIdentity
from fastapi_identity.models.user import User

from .email_outbox import EmailOutbox

__all__ = [
    "User",
    "AuthSession",
    "RefreshCredential",
    "OneTimeToken",
    "EmailOutbox",
    "EmailOTPChallenge",
    "MobileOTPChallenge",
    "AuthRateBucket",
    "OAuthTransaction",
    "SocialIdentity",
    "SignupOTPChallenge",
    "Role",
    "Permission",
    "RolePermission",
    "UserRole",
    "RBACAuditEvent",
]
