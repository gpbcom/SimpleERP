from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterator

import pytest
from fastapi import FastAPI
from starlette.testclient import TestClient

from tests.api.a2a_agent.helpers import build_agent_app, build_application
from tests.api.v1.request.status.seeder import RequestStatusSeeder


@pytest.fixture
def application(tmp_path: Path) -> FastAPI:
    return build_application(tmp_path)


@pytest.fixture
def backend(application: FastAPI) -> Iterator[TestClient]:
    with TestClient(application) as test_client:
        yield test_client


@pytest.fixture
def client(application: FastAPI) -> Iterator[TestClient]:
    with TestClient(build_agent_app(application)) as test_client:
        yield test_client


@pytest.fixture
def seed(tmp_path: Path) -> Callable[..., None]:
    return RequestStatusSeeder(tmp_path / "intake")
