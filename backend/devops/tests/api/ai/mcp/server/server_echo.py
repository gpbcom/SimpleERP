from __future__ import annotations

from typing import Sequence

from mcp.types import ContentBlock, TextContent
from starlette.responses import PlainTextResponse
from starlette.types import ASGIApp

from erp_devops.api.ai.mcp.server import McpServer
from erp_models.schema.requests.assistant.tool_arguments import McpToolArguments


class EchoServer(McpServer):
    """Helper class EchoServer of the AI tests."""

    def asgi_app(self) -> ASGIApp:
        """Return a plain text application.

        Returns:
            The result.
        """
        return PlainTextResponse("ok")

    async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]:
        """Provide call tool.

        Args:
            name (str): The name.
            arguments (McpToolArguments): The arguments.

        Returns:
            The result.
        """
        return [TextContent(type="text", text=f"{name}:{sorted(arguments.root.keys())}")]
