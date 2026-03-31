# Stage 1: Build & Package
FROM python:3.12-slim AS builder

# Install uv for insanely fast dependency resolution
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
COPY pyproject.toml uv.lock ./

# Create a virtual environment and install dependencies
RUN uv venv /opt/venv && \
    UV_PROJECT_ENVIRONMENT=/opt/venv uv sync --no-dev

# Stage 2: Minimal Runtime Image
FROM python:3.12-slim 

# Best practice: Do not run as root in production
RUN useradd -m appuser
USER appuser

WORKDIR /app

# Copy the built virtual environment from stage 1
COPY --from=builder /opt/venv /opt/venv

# Make sure the virtualenv is used by default
ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy application code
COPY --chown=appuser:appuser . /app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
