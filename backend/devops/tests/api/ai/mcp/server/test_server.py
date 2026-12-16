from __future__ import annotations

import pytest
from mcp.types import TextContent

from erp_devops.api.ai.bases.mounted_app import MountedApp
from erp_devops.api.ai.mcp.copy import CopyMcpServer
from erp_devops.api.ai.mcp.server import McpServer
from erp_models.schema.requests.assistant.tool_arguments import McpToolArguments
from tests.api.ai.mcp.server.server_echo import EchoServer
from tests.api.ai.mcp.server.server_no_tool import NoToolServer


class TestMcpServer:
    """Tests of McpServer."""

    def test_it_subclasses_the_mounted_app(self) -> None:
        """Check that it subclasses the mounted app."""
        assert issubclass(McpServer, MountedApp)

    def test_a_subclass_without_call_tool_cannot_be_instantiated(self) -> None:
        """Check that a subclass without call tool cannot be instantiated."""
        with pytest.raises(TypeError):
            NoToolServer()  # type: ignore[abstract]

    def test_the_copy_mcp_server_is_a_subclass(self) -> None:
        """Check that the copy mcp server is a subclass."""
        assert issubclass(CopyMcpServer, McpServer)

    async def test_a_subclass_call_tool_takes_the_mcp_tool_arguments(self) -> None:
        """Check that a subclass call tool takes the mcp tool arguments."""
        blocks = await EchoServer().call_tool("echo", McpToolArguments.model_validate({"a": 1}))
        assert [block.text for block in blocks if isinstance(block, TextContent)] == ["echo:['a']"]
