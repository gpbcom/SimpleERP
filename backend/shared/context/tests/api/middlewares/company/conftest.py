from __future__ import annotations

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from tests.api.middlewares.company.helpers import build_app, load_catalog


@pytest.fixture
def catalog() -> RefusalCatalog:
    """Load the catalogue the test reads.

    Returns:
        RefusalCatalog: The catalog result.
    """
    return load_catalog()


@pytest.fixture
def app() -> FastAPI:
    """Build the application behind the middleware.

    Returns:
        FastAPI: The app result.
    """
    return build_app()


@pytest.fixture
def client(app: FastAPI) -> TestClient:
    """Build the test client of the application.

    Args:
        app (FastAPI): The ``app`` fixture.

    Returns:
        TestClient: The client result.
    """
    return TestClient(app)


@pytest.fixture
def store() -> RequestContextStore:
    """Build an empty request context store.

    Returns:
        RequestContextStore: The store result.
    """
    return RequestContextStore()
