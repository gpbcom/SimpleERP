# syntax=docker/dockerfile:1
# The build context is the repository root, where the shared lock file lives.

# Stage 1: resolve and install the locked dependencies of the devops package alone.
FROM python:3.13-slim AS build
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy
WORKDIR /repo
# uv checks the lock against every workspace member, so each member's pyproject.toml must exist.
COPY .python-version pyproject.toml uv.lock ./
COPY sdk/pyproject.toml sdk/
COPY backend/models/ backend/models/
COPY backend/shared/common-storage-lib/ backend/shared/common-storage-lib/
COPY backend/shared/config/pyproject.toml backend/shared/config/
COPY backend/shared/context/pyproject.toml backend/shared/context/
COPY backend/shared/country-rules/pyproject.toml backend/shared/country-rules/
COPY backend/shared/entities/pyproject.toml backend/shared/entities/
COPY backend/shared/lifecycle/pyproject.toml backend/shared/lifecycle/
COPY backend/shared/logging/pyproject.toml backend/shared/logging/
COPY backend/shared/metering/pyproject.toml backend/shared/metering/
COPY backend/shared/outbox/pyproject.toml backend/shared/outbox/
COPY backend/shared/testing/pyproject.toml backend/shared/testing/
COPY backend/platform/pyproject.toml backend/platform/
COPY backend/devops/ backend/devops/
RUN uv sync --locked --no-dev --package devops --no-editable

# Stage 2: the slim image that serves the application.
FROM python:3.13-slim AS runtime
ENV PATH=/opt/venv/bin:$PATH \
    PYTHONUNBUFFERED=1
# A new value per CI run (images.yml) makes this layer miss the build cache, so the security fixes published since
# the layer was cached always reach the image.
ARG OS_PACKAGES_REFRESH
RUN echo "Refreshing the OS packages (${OS_PACKAGES_REFRESH})." \
    && apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/* \
    && python -m pip uninstall -y pip \
    && useradd --system --uid 10002 --no-create-home devops
COPY --from=build /opt/venv /opt/venv
WORKDIR /app
COPY backend/devops/conf/ conf/
COPY backend/shared/common-storage-lib/conf/databases.yaml conf/databases.yaml
RUN mkdir -p logs && chown devops logs
USER devops
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/v1/health', timeout=3)"]
CMD ["uvicorn", "--factory", "erp_devops.api.app:AppFactory.create", "--host", "0.0.0.0", "--port", "8000"]
