.PHONY: sync lint test build services migrate
sync:
	uv sync --locked
lint:
	uv run --locked ruff check .
	uv run --locked ruff format --check .
	uv run --locked mypy src
test:
	uv run --locked pytest -q --cov=fastapi_identity --cov-branch --junitxml=tests.xml
build:
	uv build --wheel
services:
	docker compose up -d postgres mailpit
migrate:
	docker compose run --rm migrate
