from __future__ import annotations

from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.assistant_mcp_server.helpers import list_tools


class TestWiring:
    """The tests of how the assistant MCP server is mounted in the application."""

    @pytest.fixture
    def live(self, devops_config: DevOpsConfig) -> Iterator[TestClient]:
        """Serve the whole application in a test client, for the duration of one test.

        Args:
            devops_config (DevOpsConfig): The configuration of the application under test.

        Yields:
            TestClient: A client of the started application, closed when the test ends.
        """
        with TestClient(AppFactory(devops_config).build()) as client:
            yield client

    def test_the_assistant_tools_are_served_at_their_own_path(self, live: TestClient) -> None:
        """Check that the tools of the owner role, listed at the assistant path, include ``request-status-get``.

        Args:
            live (TestClient): The client of the started application.
        """
        names = {tool["name"] for tool in list_tools(live, "owner", path="/assistant/mcp/")}
        assert "request-status-get" in names

    def test_the_copy_tools_are_still_served_at_the_mcp_path(self, live: TestClient) -> None:
        """Check that the tools listed at the ``/mcp/`` path still include ``copy_status``.

        Args:
            live (TestClient): The client of the started application.
        """
        names = {tool["name"] for tool in list_tools(live, path="/mcp/")}
        assert "copy_status" in names

    @pytest.mark.parametrize("prefix", ["/assistant", "/a2a"])
    def test_the_openapi_document_holds_no_mounted_path(self, live: TestClient, prefix: str) -> None:
        """Check that no path of the OpenAPI document starts with the prefix of a mounted server.

        Args:
            live (TestClient): The client of the started application.
            prefix (str): The mount prefix, ``/assistant`` or ``/a2a``.
        """
        paths = live.get("/openapi.json").json()["paths"]
        assert [path for path in paths if path.startswith(prefix)] == []
