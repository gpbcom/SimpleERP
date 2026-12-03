from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, Optional

# Third-party imports
from fastapi import APIRouter, Body, Request, status
from fastapi.responses import JSONResponse
from pydantic import JsonValue

# First-party imports
from erp_devops.api.v1.resource_router import ResourceRouter
from erp_devops.models.copies.api.copy_summary import CopySummary
from erp_devops.models.copies.enums import CopyState
from erp_devops.models.masked_copies.masked_copy import MaskedCopy
from erp_devops.models.mcp_configs.mcp_config import McpConfig
from erp_devops.models.mcp_server_entries.mcp_server_entry import McpServerEntry
from erp_devops.models.refresh.refresh import RefreshRequest
from erp_devops.service.assemblies.copy_services import CopyServices
from erp_devops.service.copy.exceptions.copy_errors import (
    SECopyNotFoundError,
    SECopyReadRefusedError,
    SECopyRefreshFailedError,
)


class CopiesRouter(ResourceRouter):
    """Serve the masked copy routes: refresh, status and MCP configuration (D442, BR-F25-04, BR-F25-13, REQ-T09-07).

    Attributes:
        PREFIX (ClassVar[str]): The path prefix of the routes.
        SERVER_NAME (ClassVar[str]): The name of the MCP server of a copy.
        RUN_HEADER (ClassVar[str]): The header that names the run on each MCP call.
        MCP_PATH (ClassVar[str]): The path of the MCP endpoint, under the base address of the request.
        NOT_FOUND_CAUSE (ClassVar[str]): The name of the error that says a company has no data to copy.
        services (CopyServices): The assembled services of the copies.
        logger (Logger): Logger instance.

    Notes:
        - **Only ``POST`` and ``GET`` are routed**, so any write method on a copy answers 405.
        - **The routes raise their errors**: the problem handler registered by the application answers them, with a
          body that names the fields at fault and never a value.
        - The api layer reaches the copies through ``CopyServices`` and never imports ``storage``.
        - A company held for a person (BR-F25-13) answers a summary, and its MCP configuration answers 409.
    """

    PREFIX: ClassVar[str] = "/v1/copies"
    SERVER_NAME: ClassVar[str] = "simpleerp-copy"
    RUN_HEADER: ClassVar[str] = "X-SimpleERP-Run"
    MCP_PATH: ClassVar[str] = "mcp/"
    NOT_FOUND_CAUSE: ClassVar[str] = "SECompanySourceNotFoundError"

    def __init__(self, services: CopyServices, logger: Optional[Logger] = None) -> None:
        """Store the services.

        Args:
            services (CopyServices): The assembled services of the copies.
            logger (Optional[Logger]): Logger instance.
        """
        self.services = services
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _summary_of(self, copy: MaskedCopy) -> JSONResponse:
        """Answer the summary of a copy.

        Args:
            copy (MaskedCopy): The copy.

        Returns:
            JSONResponse: The ``CopySummary`` with 200.
        """
        summary = CopySummary(
            run_id=copy.run_id, company_id=copy.company_id, state=copy.state, refreshed_at=copy.refreshed_at
        )
        self.logger.debug("Built the summary of run %s.", copy.run_id)
        return JSONResponse(status_code=status.HTTP_200_OK, content=summary.model_dump(mode="json"))

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def router(self) -> APIRouter:
        """The router, with its three routes.

        Returns:
            APIRouter: The router of prefix ``/v1/copies``.
        """
        self.logger.debug("Building the router of the copies.")
        router = APIRouter(prefix=self.PREFIX, tags=["Copies"])
        router.add_api_route("", self.refresh, methods=["POST"], summary="Refresh the masked copy of a run.")
        router.add_api_route("/{run_id}", self.status, methods=["GET"], summary="Give the state of a copy.")
        router.add_api_route(
            "/{run_id}/mcp-config", self.mcp_config, methods=["GET"], summary="Give the MCP configuration of a copy."
        )
        self.logger.info("Built the router of the copies with %d routes.", len(router.routes))
        return router

    async def refresh(
        self, payload: Annotated[Dict[str, JsonValue], Body(description="The company and run to copy.")]
    ) -> JSONResponse:
        """Answer ``POST /v1/copies``: refresh the copy of a company for a run.

        Args:
            payload (Dict[str, JsonValue]): The body, validated here with ``RefreshRequest``.

        Returns:
            JSONResponse: The summary with 200.

        Raises:
            SECopyNotFoundError: If the company has no data to copy, answered 404 by the problem handler.
            SECopyRefreshFailedError: If the copy could not be refreshed, answered 502 by the problem handler.

        Notes:
            The body is validated inside the endpoint, so that a model exception is a 422 and never a 500.
        """
        refresh = RefreshRequest.model_validate(payload)
        job = self.services.refresh_factory(refresh.run_id, refresh.company_id).create()
        try:
            await job.execute()
        except SECopyRefreshFailedError as error:
            if type(error.__cause__).__name__ == self.NOT_FOUND_CAUSE:
                self.logger.error("Answered 404 for the refresh of run %s.", refresh.run_id)
                raise SECopyNotFoundError(f"Company not found: {refresh.company_id!r}.") from error
            self.logger.error("Answered 502 for the refresh of run %s.", refresh.run_id)
            raise
        if job.copy is None:
            self.logger.error("Answered 502 for the refresh of run %s, which saved no copy.", refresh.run_id)
            raise SECopyRefreshFailedError(f"Refresh failed: run {refresh.run_id!r} saved no copy.")
        self.logger.info("Answered the refresh of run %s as %s.", refresh.run_id, job.state.value)
        return self._summary_of(job.copy)

    async def status(self, run_id: str) -> JSONResponse:
        """Answer ``GET /v1/copies/{run_id}``: give the summary of a copy.

        Args:
            run_id (str): The run.

        Returns:
            JSONResponse: The summary with 200.
        """
        copy = await self.services.read_service.copy_of(run_id)
        self.logger.info("Answered the status of run %s.", run_id)
        return self._summary_of(copy)

    async def mcp_config(self, run_id: str, request: Request) -> JSONResponse:
        """Answer ``GET /v1/copies/{run_id}/mcp-config``: give the file ``claude --mcp-config`` reads.

        Args:
            run_id (str): The run.
            request (Request): The request, whose base address is the one of the MCP server.

        Returns:
            JSONResponse: The configuration with 200.

        Raises:
            SECopyReadRefusedError: If the copy is not ready, answered 409 by the problem handler.
        """
        copy = await self.services.read_service.copy_of(run_id)
        if copy.state is not CopyState.READY:
            self.logger.error("Answered 409 for the MCP configuration of run %s.", run_id)
            raise SECopyReadRefusedError(f"Copy not ready: run {run_id!r}.")
        entry = McpServerEntry(
            type=McpServerEntry.TYPE_HTTP,
            url=f"{request.base_url}{self.MCP_PATH}",
            headers={self.RUN_HEADER: run_id},
        )
        config = McpConfig(mcpServers={self.SERVER_NAME: entry})
        self.logger.info("Answered the MCP configuration of run %s.", run_id)
        return JSONResponse(status_code=status.HTTP_200_OK, content=config.model_dump(mode="json", by_alias=True))
