# FastAPI Identity

Reusable email/password and email/mobile OTP authentication, JWT sessions,
and role-based authorization for FastAPI. Version **0.1.0a1** is an alpha,
not a production-ready release. Package and API contracts may change.

## Installation preview

After this branch passes review and CI, install a wheel built from its pinned
commit, or install from an explicitly selected Git revision.

```bash
uv add "fastapi-identity @ git+https://github.com/nabeelahmdd/fastapi-identity.git@<reviewed-commit>"
```

No PyPI publication yet. Python 3.12 and PostgreSQL are required.

## Mounting on a host application

```python
from fastapi import FastAPI
from fastapi_identity import mount_identity

app = FastAPI()
mount_identity(app)
```

Set DATABASE_URL, APP_ENV, JWT_PRIVATE_KEY_FILE, JWT_PUBLIC_KEY_FILE,
JWT_ISSUER, JWT_AUDIENCE and separate deployment secrets before importing.
For email/password use AUTH__EMAIL_PASSWORD=true and configure email delivery.
For email OTP-only set AUTH__EMAIL_PASSWORD=false, AUTH__EMAIL_OTP=true,
EMAIL_OTP_HMAC_KEY (32 random bytes in hex) and EMAIL_OUTBOX_KEY (Fernet key).
Mobile OTP additionally needs mobile HMAC/encryption keys and SMS credentials.
Google is opt-in; Apple/GitHub are not enabled. See core/config.py.

Call configure_identity(Settings(...), session_factory=...) before mounting
to inject host settings and an optional host-owned async SQLAlchemy session
factory. One isolated Identity configuration per process; no per-request
configuration changes. The caller owns the injected factory lifecycle.
For the default package-owned engine, call close_identity() in host shutdown.
Routes are fixed under /api/v1/auth because refresh-cookie paths must match.

```bash
identity-migrate upgrade head
identity-migrate check
identity-email-worker --loop
identity-signup-worker
identity-sms-worker
```

Only run workers for enabled features. Migrations use identity_alembic_version
and are for fresh, dedicated identity databases. Never apply them blindly
to existing user tables: adoption of an existing CommercePilot database
requires an explicit validated migration strategy. Downgrades can delete data.

## Authorization

Use permission_required("resource:read") as a FastAPI dependency. All checks
validate the session and query current grants. TrustedRBAC is a server-only
provisioning interface with transactional audit events; it does not authenticate
operators. Do not expose it directly to HTTP input. Host applications must
implement strong administrator authentication and resource ownership checks.
No role or staff flag grants implicit access.

## Status and provenance

Source extracted from the repository owner's identity module at a pinned
reviewed revision. No application records, project data, deployment credentials,
or retired organization/project migration code are included. Test keys are
ephemeral or synthetic. Source publication authorized by the repository owner;
an open-source license has not yet been selected. Public visibility is not a
license grant. No release tag or registry publication until owner approval.

CI gates: Ruff, mypy, PostgreSQL migrations, regression tests and clean wheel
installs in password-only and OTP-only applications. Live SMTP/SMS/OAuth,
full operational hardening and existing-database adoption remain release gates.
