from __future__ import annotations

import pytest

from erp_devops.api.copy_mcp_server.copy_mcp_server import CopyMcpServer
from erp_devops.api.mcp_server.mcp_server import McpServer
from erp_devops.api.mounted_app.mounted_app import MountedApp
from tests.api.mcp_server.mcp_server_no_tool import NoToolServer


class TestMcpServer:
    def test_it_subclasses_the_mounted_app(self) -> None:
        assert issubclass(McpServer, MountedApp)

    def test_a_subclass_without_call_tool_cannot_be_instantiated(self) -> None:
        with pytest.raises(TypeError):
            NoToolServer()  # type: ignore[abstract]

    def test_the_copy_mcp_server_is_a_subclass(self) -> None:
        assert issubclass(CopyMcpServer, McpServer)
