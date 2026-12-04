from __future__ import annotations

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from erp_context.storage.request_context.request_context import RequestContextStore
from erp_models.catalogs.refusal.refusal_catalog import RefusalCatalog
from tests.api.company_context.helpers import build_app, load_catalog


@pytest.fixture
def catalog() -> RefusalCatalog:
    return load_catalog()


@pytest.fixture
def app() -> FastAPI:
    return build_app()


@pytest.fixture
def client(app: FastAPI) -> TestClient:
    return TestClient(app)


@pytest.fixture
def store() -> RequestContextStore:
    return RequestContextStore()
