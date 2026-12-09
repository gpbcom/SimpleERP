from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from tests.api.assistant_mcp_server.helpers import config_of, list_tools


class TestWiring:
    @pytest.fixture
    def live(self, tmp_path: Path) -> Iterator[TestClient]:
        with TestClient(AppFactory(config_of(tmp_path)).build()) as client:
            yield client

    def test_the_assistant_tools_are_served_at_their_own_path(self, live: TestClient) -> None:
        names = {tool["name"] for tool in list_tools(live, "owner", path="/assistant/mcp/")}
        assert "request-status-get" in names

    def test_the_copy_tools_are_still_served_at_the_mcp_path(self, live: TestClient) -> None:
        names = {tool["name"] for tool in list_tools(live, path="/mcp/")}
        assert "copy_status" in names

    @pytest.mark.parametrize("prefix", ["/assistant", "/a2a"])
    def test_the_openapi_document_holds_no_mounted_path(self, live: TestClient, prefix: str) -> None:
        paths = live.get("/openapi.json").json()["paths"]
        assert [path for path in paths if path.startswith(prefix)] == []
