from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.storage.copy_read.copy_read import CopyReadRepository
from tests.api.copy_mcp_servers.helpers import audit_path_of, build_app


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    with TestClient(build_app(tmp_path)) as test_client:
        yield test_client


@pytest.fixture
def audit(tmp_path: Path) -> CopyReadRepository:
    return CopyReadRepository(audit_path_of(tmp_path))
