FROM python:3.14-alpine
WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY main.py .
COPY bot/ bot/
COPY migrations/ migrations/

ENV PATH="/app/.venv/bin:$PATH"
ENV DATABASE_PATH=/data/database.sqlite
ENV MIGRATIONS_DIR=/app/migrations
VOLUME /data

CMD ["python", "-u", "main.py"]