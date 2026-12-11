from __future__ import annotations

# Standard library imports
from contextlib import AbstractAsyncContextManager
from contextvars import ContextVar
from logging import Logger, getLogger
from typing import ClassVar, List, Mapping, Optional, Sequence

# Third-party imports
from mcp.server.context import CallNext, HandlerResult, ServerRequestContext
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import CallToolResult, ContentBlock, ListToolsResult, TextContent, Tool, ToolAnnotations
from starlette.types import ASGIApp

# First-party imports
from erp_devops.api.mcp_server.mcp_server import McpServer
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.enums import ToolEffect
from erp_models.ids.company_id import CompanyId
from erp_models.outputs.assistant.enums import ToolOutcomeStatus
from erp_models.schema.requests.assistant.tool_arguments import McpToolArguments
from erp_models.schema.requests.assistant.tool_call import AssistantToolCall


class AssistantMcpServer(McpServer):
    """Serve every F25 action as an MCP tool, to the assistant and other MCP clients (BR-F3-34, D411).

    Attributes:
        NAME (ClassVar[str]): The name of the MCP server.
        LIST_METHOD (ClassVar[str]): The JSON-RPC method of a tool listing.
        CALL_METHOD (ClassVar[str]): The JSON-RPC method of a tool call.
        HEADERS (ClassVar[ContextVar]): The headers of the HTTP request being served, none outside one.
        runner (ToolRunner): The runner that answers every call, with the caller's rights.
        logger (Logger): Logger instance.
        mcp (MCPServer): The SDK server, stateless and with JSON responses.
        app (ASGIApp): The streamable HTTP application.

    Notes:
        - **The role and the company come from the request headers, never from the arguments of a tool.**
        - **A tool is listed only to a role that may call it, and a write is confirmed before it runs.**
        - The SDK server holds no tool of its own: ``serve`` answers the listing and the calls from the runner.
        - Neither the company nor any value is logged.
    """

    NAME: ClassVar[str] = "simpleerp-devops-tools"
    LIST_METHOD: ClassVar[str] = "tools/list"
    CALL_METHOD: ClassVar[str] = "tools/call"
    HEADERS: ClassVar[ContextVar[Optional[Mapping[str, str]]]] = ContextVar("assistant-mcp-headers", default=None)

    def __init__(self, runner: ToolRunner, logger: Optional[Logger] = None) -> None:
        """Build the server and create its application.

        Args:
            runner (ToolRunner): The runner that answers every call.
            logger (Optional[Logger]): Logger instance.
        """
        self.runner = runner
        self.logger = logger if logger else getLogger(__name__)
        self.mcp: MCPServer = MCPServer(self.NAME, middleware=[self.serve])
        self.app: ASGIApp = self.mcp.streamable_http_app(
            streamable_http_path="/",
            json_response=True,
            stateless_http=True,
            transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
        )

    ############################
    # Internal Helpers Methods #
    ############################

    def _header(self, name: str) -> Optional[str]:
        """Read one header of the current HTTP request.

        Args:
            name (str): The header name.

        Returns:
            Optional[str]: The header, or none without an HTTP request or without that header.
        """
        headers = self.HEADERS.get()
        value = headers.get(name) if headers is not None else None
        if value is None or not value.strip():
            self.logger.debug("The request carries no %s header.", name)
            return None
        return value.strip()

    ############################
    # Publicly Exposed Methods #
    ############################

    def asgi_app(self) -> ASGIApp:
        """Return the streamable HTTP application, to mount at ``/assistant/mcp``.

        Returns:
            ASGIApp: The application, served at its root.
        """
        return self.app

    def lifespan(self) -> AbstractAsyncContextManager[None]:
        """Return the context manager that runs the session manager of the application.

        Returns:
            AbstractAsyncContextManager[None]: The context to enter while the application serves.
        """
        return self.mcp.session_manager.run()

    async def list_tools(self) -> List[Tool]:
        """List the tools the caller's role may call.

        Returns:
            List[Tool]: One tool per catalogue entry of the role of the request, none without a role.
        """
        self.logger.info("Start listing the %s.", "tools")
        role = self._header(ToolRunner.ROLE_HEADER)
        tools = [
            Tool(
                name=tool.name,
                description=self.runner.description(tool),
                input_schema=self.runner.input_schema(tool).root,
                annotations=ToolAnnotations(
                    read_only_hint=tool.effect is ToolEffect.READ,
                    destructive_hint=tool.effect is ToolEffect.IRREVERSIBLE,
                ),
            )
            for tool in self.runner.catalog.tools_for(role)
        ]
        self.logger.info("Listed %d tools for the role %s.", len(tools), role)
        return tools

    async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]:
        """Run one tool through the runner, with the role and the company of the request.

        Args:
            name (str): The tool called.
            arguments (McpToolArguments): The arguments of the call.

        Returns:
            Sequence[ContentBlock]: The outcome as JSON text, when it is served or awaits the confirmation.

        Raises:
            ToolError: When the call is refused, invalid or failed, with the outcome as JSON text.
        """
        self.logger.info("Start call of tool %s.", name if self.runner.catalog.tool(name) is not None else "-")
        company = self._header(ToolRunner.COMPANY_HEADER)
        call = AssistantToolCall(
            tool=name,
            arguments=arguments.root,
            role=self._header(ToolRunner.ROLE_HEADER),
            company=CompanyId(value=company) if company is not None else None,
        )
        outcome = await self.runner.invoke(call)
        text = outcome.model_dump_json()
        if outcome.status in (ToolOutcomeStatus.SERVED, ToolOutcomeStatus.CONFIRMATION_NEEDED):
            self.logger.info("Answered the call of tool %s: %s.", name, outcome.status.value)
            return [TextContent(type="text", text=text)]
        self.logger.error("Refused the call of tool %s: %s.", name, outcome.status.value)
        raise ToolError(text)

    async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult:
        """Answer the listing and the calls from the runner, and pass every other request on.

        Args:
            ctx (ServerRequestContext): The context of the request, with its method and raw parameters.
            call_next (CallNext): The rest of the chain.

        Returns:
            HandlerResult: The listing, the result of the call, or the answer of the chain.

        Notes:
            - The parameters are named as ``ServerMiddleware`` names them, so that the SDK takes the method.
            - Runs for every event: the listing and each call are logged by ``list_tools`` and ``call_tool``.
        """
        if ctx.method not in (self.LIST_METHOD, self.CALL_METHOD):
            return await call_next(ctx)
        token = self.HEADERS.set(getattr(ctx.request, "headers", None))
        try:
            if ctx.method == self.LIST_METHOD:
                return ListToolsResult(tools=await self.list_tools())
            params = ctx.params or {}
            raw = params.get("arguments")
            arguments = McpToolArguments(dict(raw) if isinstance(raw, dict) else {})
            try:
                content = await self.call_tool(str(params.get("name", "")), arguments)
            except ToolError as error:
                return CallToolResult(content=[TextContent(type="text", text=str(error))], is_error=True)
            return CallToolResult(content=list(content))
        finally:
            self.HEADERS.reset(token)
