from __future__ import annotations

from starlette.responses import PlainTextResponse
from starlette.types import ASGIApp

from erp_devops.api.mcp_server.mcp_server import McpServer


class NoToolServer(McpServer):
    def asgi_app(self) -> ASGIApp:
        return PlainTextResponse("ok")
