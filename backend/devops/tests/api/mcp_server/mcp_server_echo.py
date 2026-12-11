from __future__ import annotations

from typing import Sequence

from mcp.types import ContentBlock, TextContent
from starlette.responses import PlainTextResponse
from starlette.types import ASGIApp

from erp_devops.api.mcp_server.mcp_server import McpServer
from erp_models.schema.requests.assistant.tool_arguments import McpToolArguments


class EchoServer(McpServer):
    def asgi_app(self) -> ASGIApp:
        return PlainTextResponse("ok")

    async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]:
        return [TextContent(type="text", text=f"{name}:{sorted(arguments.root.keys())}")]
