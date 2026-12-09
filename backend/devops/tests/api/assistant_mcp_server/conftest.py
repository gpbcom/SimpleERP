from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from fastapi import FastAPI
from starlette.testclient import TestClient

from tests.api.assistant_mcp_server.helpers import build_application, build_mcp_app
from tests.api.v1.request.status.seeder import RequestStatusSeeder


@pytest.fixture
def application(tmp_path: Path) -> FastAPI:
    return build_application(tmp_path)


@pytest.fixture
def client(application: FastAPI) -> Iterator[TestClient]:
    with TestClient(build_mcp_app(application)) as test_client:
        yield test_client


@pytest.fixture
def seed(tmp_path: Path) -> RequestStatusSeeder:
    return RequestStatusSeeder(tmp_path / "intake")
