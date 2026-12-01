# Local development

Install Docker Compose, uv and Python 3.12. Run `make sync` and
`uv run pre-commit install`. Start isolated local PostgreSQL and Mailpit with
`make services`. Set DATABASE_URL to
`postgresql+asyncpg://identity:local_only@127.0.0.1:55432/identity` for host
commands. Run `make migrate`, then `make lint` and `make test`.
Mailpit UI is http://127.0.0.1:8025. These services are local-only.

Generate a unique Fernet EMAIL_OUTBOX_KEY locally and export it before
starting the email worker with `docker compose --profile workers up -d email-worker`.
Use the same key in the host application. Never commit keys. For OTP workers,
configure the required provider flags and keys and run the installed
identity-signup-worker or identity-sms-worker entry point separately.
The image contains the package, not a host API; mount Identity in your own app.
Run migrations before starting workers. Stop services with docker compose down
(without -v to preserve local data).

## Evidence and limitations

Baseline standalone head f0bd40cae978d71e4b92fdcc9e5a0233dc61202b passed
CI run 46662607032. This change adds local tooling and image smoke CI;
installed-wheel end-to-end authentication, RBAC concurrency and migration
adoption remain pending. No live delivery or production deployment is implied.
