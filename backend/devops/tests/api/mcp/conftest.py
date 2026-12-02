from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.storage.copy.copy_repository import CopyRepository
from tests.api.mcp.helpers import audit_path_of, build_app


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    with TestClient(build_app(tmp_path)) as test_client:
        yield test_client


@pytest.fixture
def audit(tmp_path: Path) -> CopyRepository:
    return CopyRepository(tmp_path / "source", tmp_path / "copies", audit_path_of(tmp_path))
