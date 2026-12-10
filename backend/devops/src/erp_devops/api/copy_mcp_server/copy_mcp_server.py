from __future__ import annotations

# Standard library imports
import json
from contextlib import AbstractAsyncContextManager
from logging import Logger, getLogger
from typing import ClassVar, List, Mapping, NoReturn, Optional, Sequence

# Third-party imports
from mcp.server.context import CallNext, HandlerResult, ServerRequestContext
from mcp.server.mcpserver import Context, MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import CallToolResult, ContentBlock, TextContent, ToolAnnotations
from starlette.types import ASGIApp

# First-party imports
from erp_devops.api.mcp_server.mcp_server import McpServer
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import SECopyReadRefusedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool
from erp_models.schema.requests.assistant.tool_arguments import McpToolArguments


class CopyMcpServer(McpServer):
    """Serve the five read-only tools of a masked copy over MCP, for the agent of a run (BR-F25-04, REQ-T09-07, D442).

    Attributes:
        CALL_METHOD (str): The JSON-RPC method of a tool call.
        RUN_HEADER (str): The request header that carries the run of the caller.
        UNKNOWN_COMPANY (str): The company audited for a call that names none.
        copy_service (CopyService): The service every call is answered from.
        logger (Logger): Logger instance.
        mcp (MCPServer): The SDK server that holds the tools.
        app (ASGIApp): The streamable HTTP application, stateless and with JSON responses.

    Notes:
        - **Every call is answered by ``copy_service.get``, which audits it, served or refused.**
        - **A tool that is not one of ``CopyTool`` is never run: it is sent to ``copy_service.get`` to be refused.**
        - The run comes from the request header, never from the arguments of the tool.
        - **An unknown tool is stopped by the middleware ``refuse_unknown_tool``**, before the SDK looks it up.
        - No value read is logged, only the run, the tool and the kind of failure.
    """

    CALL_METHOD: ClassVar[str] = "tools/call"
    RUN_HEADER: ClassVar[str] = "X-SimpleERP-Run"
    UNKNOWN_COMPANY: ClassVar[str] = "unknown"

    def __init__(self, copy_service: CopyService, logger: Optional[Logger] = None) -> None:
        """Build the server, register its five tools and create its application.

        Args:
            copy_service (CopyService): The service every call is answered from.
            logger (Optional[Logger]): Logger instance.
        """
        self.copy_service = copy_service
        self.logger = logger if logger else getLogger(__name__)
        self.mcp: MCPServer = MCPServer("simpleerp-copy", middleware=[self.refuse_unknown_tool])
        annotations = ToolAnnotations(read_only_hint=True)
        tools = {
            CopyTool.COPY_STATUS: self.copy_status,
            CopyTool.COPY_LOGS: self.copy_logs,
            CopyTool.COPY_EVENTS: self.copy_events,
            CopyTool.COPY_METRICS: self.copy_metrics,
            CopyTool.COPY_BROWSE: self.copy_browse,
        }
        for tool, method in tools.items():
            self.mcp.add_tool(method, name=tool.value, annotations=annotations, structured_output=False)
        self.app: ASGIApp = self.mcp.streamable_http_app(
            streamable_http_path="/",
            json_response=True,
            stateless_http=True,
            transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
        )
        self.logger.debug("Registered %d copy tools.", len(tools))

    ############################
    # Internal Helpers Methods #
    ############################

    def _run_of_request(self, headers: Optional[Mapping[str, str]]) -> RecordId:
        """Read the run of the current request from its header.

        Args:
            headers (Optional[Mapping[str, str]]): The headers of the request, or none outside HTTP.

        Returns:
            RecordId: The run.

        Raises:
            ToolError: When the request carries no run header.
        """
        run_id = headers.get(self.RUN_HEADER) if headers is not None else None
        if run_id is None or not run_id.strip():
            self.logger.error("A call came without its run header.")
            raise ToolError(f"Refused: the {self.RUN_HEADER} header is missing.")
        return RecordId(value=run_id)

    async def _refuse(self, name: str, company_id: CompanyId, headers: Optional[Mapping[str, str]]) -> NoReturn:
        """Send a call of an unknown tool to the copy service, which refuses and audits it.

        Args:
            name (str): The tool called.
            company_id (CompanyId): The company asked for.
            headers (Optional[Mapping[str, str]]): The headers of the request.

        Raises:
            ToolError: Always: when the run header is missing, when the service refuses the call, and when it does not.
        """
        run_id = self._run_of_request(headers)
        try:
            await self.copy_service.get(run_id, name, company_id)
        except SECopyReadRefusedError as error:
            self.logger.error("Refused the unknown tool %s for run %s.", name, run_id.value)
            raise ToolError(str(error)) from error
        self.logger.error("The unknown tool %s was served for run %s.", name, run_id.value)
        raise ToolError(f"Refused: {name!r} is not a read tool of the copy.")

    async def _serve(self, context: Context, tool: CopyTool, company_id: CompanyId, page: Optional[str] = None) -> str:
        """Answer one call of a known tool from the copy service.

        Args:
            context (Context): The context of the call, which carries its request headers.
            tool (CopyTool): The tool called.
            company_id (CompanyId): The company asked for.
            page (Optional[str]): The record kind to browse.

        Returns:
            str: The answer, masked, as JSON text.

        Raises:
            ToolError: When the run header is missing or the read is refused.
        """
        run_id = self._run_of_request(context.headers)
        try:
            content = await self.copy_service.get(run_id, tool.value, company_id, page)
        except SECopyReadRefusedError as error:
            self.logger.error("Refused the call of tool %s for run %s.", tool.value, run_id.value)
            raise ToolError(str(error)) from error
        self.logger.debug("Answered the call of tool %s for run %s.", tool.value, run_id.value)
        return json.dumps(content, ensure_ascii=False)

    ############################
    # Publicly Exposed Methods #
    ############################

    def asgi_app(self) -> ASGIApp:
        """Return the streamable HTTP application, to mount at ``/mcp``.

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

    async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]:
        """Run one tool through the SDK server and return its content.

        Args:
            name (str): The tool called.
            arguments (McpToolArguments): The arguments of the call.

        Returns:
            Sequence[ContentBlock]: The content of the answer.

        Raises:
            ToolError: When the tool is unknown, its arguments are invalid or the read is refused.
        """
        self.logger.info("Start calling the tool %s.", name)
        result = await self.mcp.call_tool(name, dict(arguments.root))
        if not isinstance(result, CallToolResult):
            self.logger.error("The tool %s asked for more input.", name)
            raise ToolError(f"Refused: {name!r} asked for more input.")
        self.logger.debug("Ran the tool %s through the SDK server.", name)
        return result.content

    async def copy_status(self, company_id: CompanyId, context: Context) -> str:
        """Read the state of the copy.

        Args:
            company_id (CompanyId): The company of the run.
            context (Context): The context of the call, given by the SDK.

        Returns:
            str: The answer, as JSON text.
        """
        self.logger.info("Start reading the status of the copy.")
        return await self._serve(context, CopyTool.COPY_STATUS, company_id)

    async def copy_logs(self, company_id: CompanyId, context: Context) -> str:
        """Read the logs of the copy.

        Args:
            company_id (CompanyId): The company of the run.
            context (Context): The context of the call, given by the SDK.

        Returns:
            str: The answer, as JSON text.
        """
        self.logger.info("Start reading the logs of the copy.")
        return await self._serve(context, CopyTool.COPY_LOGS, company_id)

    async def copy_events(self, company_id: CompanyId, context: Context) -> str:
        """Read the events of the copy.

        Args:
            company_id (CompanyId): The company of the run.
            context (Context): The context of the call, given by the SDK.

        Returns:
            str: The answer, as JSON text.
        """
        self.logger.info("Start reading the events of the copy.")
        return await self._serve(context, CopyTool.COPY_EVENTS, company_id)

    async def copy_metrics(self, company_id: CompanyId, context: Context) -> str:
        """Read the metrics of the copy.

        Args:
            company_id (CompanyId): The company of the run.
            context (Context): The context of the call, given by the SDK.

        Returns:
            str: The answer, as JSON text.
        """
        self.logger.info("Start reading the metrics of the copy.")
        return await self._serve(context, CopyTool.COPY_METRICS, company_id)

    async def copy_browse(self, company_id: CompanyId, context: Context, page: Optional[str] = None) -> str:
        """Browse the records of the copy.

        Args:
            company_id (CompanyId): The company of the run.
            context (Context): The context of the call, given by the SDK.
            page (Optional[str]): The record kind to read, or none to list the kinds.

        Returns:
            str: The answer, as JSON text.
        """
        self.logger.info("Start reading the browse of the copy.")
        return await self._serve(context, CopyTool.COPY_BROWSE, company_id, page)

    async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult:
        """Pass every request on, but answer a call of a tool that is not a read tool with a refusal, audited.

        Args:
            ctx (ServerRequestContext): The context of the request, with its method and raw parameters.
            call_next (CallNext): The rest of the chain, which looks the tool up and runs it.

        Returns:
            HandlerResult: The answer of the chain, or the refusal of an unknown tool as an error result.

        Notes:
            - The parameters are named as ``ServerMiddleware`` names them, so that the SDK takes the method.
            - **An unknown tool is never run**: ``copy_service.get`` refuses it and audits it by name.
            - Runs for every event: a refusal is logged by ``_refuse``, and a served call by ``_serve``.
        """
        params = ctx.params or {}
        name = params.get("name")
        known: List[str] = [tool.value for tool in CopyTool]
        if ctx.method == self.CALL_METHOD and isinstance(name, str):
            self.logger.info("Start checking the call of the tool %s.", name)
        if ctx.method != self.CALL_METHOD or not isinstance(name, str) or name in known:
            return await call_next(ctx)
        arguments = params.get("arguments")
        company = arguments.get("company_id") if isinstance(arguments, dict) else None
        company_id = CompanyId(value=company if isinstance(company, str) and company.strip() else self.UNKNOWN_COMPANY)
        try:
            await self._refuse(name, company_id, getattr(ctx.request, "headers", None))
        except ToolError as error:
            return CallToolResult(content=[TextContent(type="text", text=str(error))], is_error=True)
