from __future__ import annotations

# Standard library imports
import json
from contextlib import AbstractAsyncContextManager
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Sequence

# Third-party imports
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ContentBlock, ToolAnnotations
from pydantic import JsonValue
from starlette.types import ASGIApp

# First-party imports
from erp_devops.models.copies.enums import CopyTool
from erp_devops.service.copy.exceptions.copy_errors import SECopyReadRefusedError
from erp_devops.service.copy_read.copy_read import CopyReadService


class CopyMcpServer:
    """Serve the five read-only tools of a masked copy over MCP, for the agent of a run (BR-F25-04, REQ-T09-07, D442).

    Attributes:
        RUN_HEADER (str): The request header that carries the run of the caller.
        UNKNOWN_COMPANY (str): The company audited for a call that names none.
        read_service (CopyReadService): The service every call is answered from.
        logger (Logger): Logger instance.
        mcp (FastMCP): The SDK server that holds the tools.
        app (ASGIApp): The streamable HTTP application, stateless and with JSON responses.

    Notes:
        - **Every call is answered by ``read_service.get``, which audits it, served or refused.**
        - **A tool that is not one of ``CopyTool`` is never run: it is sent to ``read_service.get`` to be refused.**
        - The run comes from the request header, never from the arguments of the tool.
        - No value read is logged, only the run, the tool and the kind of failure.
    """

    RUN_HEADER: ClassVar[str] = "X-SimpleERP-Run"
    UNKNOWN_COMPANY: ClassVar[str] = "unknown"

    def __init__(self, read_service: CopyReadService, logger: Optional[Logger] = None) -> None:
        """Build the server, register its five tools and create its application.

        Args:
            read_service (CopyReadService): The service every call is answered from.
            logger (Optional[Logger]): Logger instance.
        """
        self.read_service = read_service
        self.logger = logger if logger else getLogger(__name__)
        self.mcp = FastMCP(
            "simpleerp-copy",
            stateless_http=True,
            json_response=True,
            streamable_http_path="/",
            transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
        )
        annotations = ToolAnnotations(readOnlyHint=True)
        tools = {
            CopyTool.COPY_STATUS: self.copy_status,
            CopyTool.COPY_LOGS: self.copy_logs,
            CopyTool.COPY_EVENTS: self.copy_events,
            CopyTool.COPY_METRICS: self.copy_metrics,
            CopyTool.COPY_BROWSE: self.copy_browse,
        }
        for tool, method in tools.items():
            self.mcp.add_tool(method, name=tool.value, annotations=annotations, structured_output=False)
        self.mcp._mcp_server.call_tool(validate_input=False)(self.call_tool)
        self.app: ASGIApp = self.mcp.streamable_http_app()
        self.logger.debug("Registered %d copy tools.", len(tools))

    ############################
    # Internal Helpers Methods #
    ############################

    def _run_of_request(self) -> str:
        """Read the run of the current request from its header.

        Returns:
            str: The run.

        Raises:
            ToolError: When the request carries no run header.
        """
        request = self.mcp.get_context().request_context.request
        run_id = request.headers.get(self.RUN_HEADER) if request is not None else None
        if run_id is None or not run_id.strip():
            self.logger.error("A call came without its run header.")
            raise ToolError(f"Refused: the {self.RUN_HEADER} header is missing.")
        return run_id.strip()

    async def _serve(self, tool: CopyTool, company_id: str, page: Optional[str] = None) -> str:
        """Answer one call of a known tool from the read service.

        Args:
            tool (CopyTool): The tool called.
            company_id (str): The company asked for.
            page (Optional[str]): The record kind to browse.

        Returns:
            str: The answer, masked, as JSON text.

        Raises:
            ToolError: When the run header is missing or the read is refused.
        """
        run_id = self._run_of_request()
        try:
            content = await self.read_service.get(run_id, tool.value, company_id, page)
        except SECopyReadRefusedError as error:
            self.logger.warning("Refused the call of tool %s for run %s.", tool.value, run_id)
            raise ToolError(str(error)) from error
        self.logger.debug("Answered the call of tool %s for run %s.", tool.value, run_id)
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

    async def copy_status(self, company_id: str) -> str:
        """Read the state of the copy.

        Args:
            company_id (str): The company of the run.

        Returns:
            str: The answer, as JSON text.
        """
        return await self._serve(CopyTool.COPY_STATUS, company_id)

    async def copy_logs(self, company_id: str) -> str:
        """Read the logs of the copy.

        Args:
            company_id (str): The company of the run.

        Returns:
            str: The answer, as JSON text.
        """
        return await self._serve(CopyTool.COPY_LOGS, company_id)

    async def copy_events(self, company_id: str) -> str:
        """Read the events of the copy.

        Args:
            company_id (str): The company of the run.

        Returns:
            str: The answer, as JSON text.
        """
        return await self._serve(CopyTool.COPY_EVENTS, company_id)

    async def copy_metrics(self, company_id: str) -> str:
        """Read the metrics of the copy.

        Args:
            company_id (str): The company of the run.

        Returns:
            str: The answer, as JSON text.
        """
        return await self._serve(CopyTool.COPY_METRICS, company_id)

    async def copy_browse(self, company_id: str, page: Optional[str] = None) -> str:
        """Browse the records of the copy.

        Args:
            company_id (str): The company of the run.
            page (Optional[str]): The record kind to read, or none to list the kinds.

        Returns:
            str: The answer, as JSON text.
        """
        return await self._serve(CopyTool.COPY_BROWSE, company_id, page)

    async def call_tool(self, name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]:
        """Run a tool called by its name, or refuse and audit a tool that is not a read tool.

        Args:
            name (str): The tool called.
            arguments (Dict[str, JsonValue]): The arguments of the call.

        Returns:
            Sequence[ContentBlock]: The content of the answer.

        Raises:
            ToolError: When the tool is unknown, the run header is missing or the read is refused.

        Notes:
            **An unknown tool is never run**: ``read_service.get`` refuses it and audits it by name.
        """
        known: List[str] = [tool.value for tool in CopyTool]
        if name in known:
            return list(await self.mcp.call_tool(name, dict(arguments)))  # type: ignore[arg-type]
        company = arguments.get("company_id")
        company_id = company if isinstance(company, str) and company.strip() else self.UNKNOWN_COMPANY
        run_id = self._run_of_request()
        try:
            await self.read_service.get(run_id, name, company_id)
        except SECopyReadRefusedError as error:
            self.logger.warning("Refused the unknown tool %s for run %s.", name, run_id)
            raise ToolError(str(error)) from error
        self.logger.error("The unknown tool %s was served for run %s.", name, run_id)
        raise ToolError(f"Refused: {name!r} is not a read tool of the copy.")
