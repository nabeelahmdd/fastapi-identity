"""Deny-by-default live role-based authorization."""

import re

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from fastapi_identity.models.rbac import (
    Permission,
    RolePermission,
    UserRole,
)
from fastapi_identity.models.user import User
from fastapi_identity.services.authentication import (
    AuthenticationService,
)
from fastapi_identity.tokens import AccessClaims


class PermissionDenied(Exception):
    """Authenticated principal lacks the required permission."""


def validate_permission_code(code: str) -> None:
    if not re.fullmatch(r"[a-z][a-z0-9_.:-]{0,149}", code):
        raise ValueError("Invalid permission code")


async def require_permission(
    session: AsyncSession, claims: AccessClaims, code: str
) -> User:
    """Check session state and current grants; never trust roles in JWT claims."""
    validate_permission_code(code)
    user = await AuthenticationService.require_authenticated_user(session, claims)
    permitted = await session.scalar(
        select(Permission.id)
        .join(RolePermission, RolePermission.permission_id == Permission.id)
        .join(UserRole, UserRole.role_id == RolePermission.role_id)
        .where(UserRole.user_id == user.id, Permission.code == code)
        .limit(1)
    )
    if permitted is None:
        raise PermissionDenied()
    return user
