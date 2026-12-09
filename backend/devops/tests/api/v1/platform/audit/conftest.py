from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.agent.devops_agent.helpers import build_client


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    return build_client(str(tmp_path))
