FROM ghcr.io/astral-sh/uv:0.13.7 AS uv
FROM python:3.12-slim AS build
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /build
COPY pyproject.toml uv.lock README.md ./
COPY src ./src
RUN uv sync --locked --no-dev --no-editable
FROM python:3.12-slim
RUN groupadd --system identity && useradd --system --gid identity --create-home identity
COPY --from=build /build/.venv /build/.venv
ENV PATH="/build/.venv/bin:$PATH" PYTHONUNBUFFERED=1
WORKDIR /home/identity
USER identity
CMD ["identity-migrate", "--help"]
