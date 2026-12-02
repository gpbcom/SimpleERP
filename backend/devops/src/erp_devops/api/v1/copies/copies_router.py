from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Annotated, ClassVar, Dict, Optional

# Third-party imports
from fastapi import APIRouter, Body, Request, status
from fastapi.responses import JSONResponse
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.api.v1.runs.run_problem_builder import RunProblemBuilder
from erp_devops.models.copies.api.copy_summary import CopySummary
from erp_devops.models.copies.api.exceptions import SEInvalidRefreshRequestException
from erp_devops.models.copies.api.mcp_config import McpConfig
from erp_devops.models.copies.api.mcp_server_entry import McpServerEntry
from erp_devops.models.copies.api.refresh_request import RefreshRequest
from erp_devops.models.copies.enums import CopyState
from erp_devops.models.copies.masked_copy import MaskedCopy
from erp_devops.service.copies.copy_services import CopyServices
from erp_devops.service.copies.exceptions import (
    SECopyNotFoundError,
    SECopyRefreshFailedError,
    SECopyRunBoundToAnotherCompanyError,
)


class CopiesRouter:
    """Serve the masked copy routes: refresh, status and MCP configuration (D442, BR-F25-04, BR-F25-13, REQ-T09-07).

    Attributes:
        PREFIX (ClassVar[str]): The path prefix of the routes.
        SERVER_NAME (ClassVar[str]): The name of the MCP server of a copy.
        RUN_HEADER (ClassVar[str]): The header that names the run on each MCP call.
        MCP_PATH (ClassVar[str]): The path of the MCP endpoint, under the base address of the request.
        NOT_FOUND_CAUSE (ClassVar[str]): The name of the error that says a company has no data to copy.
        services (CopyServices): The assembled services of the copies.
        problems (RunProblemBuilder): Builds the problem answers.
        logger (Logger): Logger instance.

    Notes:
        - **Only ``POST`` and ``GET`` are routed**, so any write method on a copy answers 405.
        - **No message of an exception reaches a body**: a body names the fields at fault and never a value.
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
        self.problems = RunProblemBuilder()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def summary_of(self, copy: MaskedCopy) -> JSONResponse:
        """Answer the summary of a copy.

        Args:
            copy (MaskedCopy): The copy.

        Returns:
            JSONResponse: The ``CopySummary`` with 200.
        """
        summary = CopySummary(
            run_id=copy.run_id, company_id=copy.company_id, state=copy.state, refreshed_at=copy.refreshed_at
        )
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
        router = APIRouter(prefix=self.PREFIX, tags=["Copies"])
        router.add_api_route("", self.refresh, methods=["POST"], summary="Refresh the masked copy of a run.")
        router.add_api_route("/{run_id}", self.status, methods=["GET"], summary="Give the state of a copy.")
        router.add_api_route(
            "/{run_id}/mcp-config", self.mcp_config, methods=["GET"], summary="Give the MCP configuration of a copy."
        )
        return router

    async def refresh(
        self, payload: Annotated[Dict[str, JsonValue], Body(description="The company and run to copy.")]
    ) -> JSONResponse:
        """Answer ``POST /v1/copies``: refresh the copy of a company for a run.

        Args:
            payload (Dict[str, JsonValue]): The body, validated here with ``RefreshRequest``.

        Returns:
            JSONResponse: The summary with 200, or a problem with 404, 409, 422 or 502.

        Notes:
            The body is validated inside the endpoint, so that a model exception is a 422 and never a 500.
        """
        try:
            refresh = RefreshRequest.model_validate(payload)
        except (SEInvalidRefreshRequestException, ValidationError) as error:
            fields = self.problems.fields_of(error)
            self.logger.warning("Refused an invalid refresh request, fields %s.", fields)
            return self.problems.problem(
                status.HTTP_422_UNPROCESSABLE_CONTENT, "The refresh request is invalid.", fields
            )
        job = self.services.refresh_factory(refresh.run_id, refresh.company_id).create()
        try:
            await job.execute()
        except SECopyRunBoundToAnotherCompanyError:
            self.logger.warning("Answered 409 for the refresh of run %s, bound to another company.", refresh.run_id)
            return self.problems.problem(
                status.HTTP_409_CONFLICT, "The run is bound to another company.", ["company_id"]
            )
        except SECopyRefreshFailedError as error:
            if type(error.__cause__).__name__ == self.NOT_FOUND_CAUSE:
                self.logger.warning("Answered 404 for the refresh of run %s.", refresh.run_id)
                return self.problems.problem(status.HTTP_404_NOT_FOUND, "The company was not found.", ["company_id"])
            self.logger.error("Answered 502 for the refresh of run %s.", refresh.run_id)
            return self.problems.problem(status.HTTP_502_BAD_GATEWAY, "The copy could not be refreshed.", [])
        if job.copy is None:
            self.logger.error("Answered 502 for the refresh of run %s, which saved no copy.", refresh.run_id)
            return self.problems.problem(status.HTTP_502_BAD_GATEWAY, "The copy could not be refreshed.", [])
        self.logger.info("Answered the refresh of run %s as %s.", refresh.run_id, job.state.value)
        return self.summary_of(job.copy)

    async def status(self, run_id: str) -> JSONResponse:
        """Answer ``GET /v1/copies/{run_id}``: give the summary of a copy.

        Args:
            run_id (str): The run.

        Returns:
            JSONResponse: The summary with 200, or a problem with 404.
        """
        try:
            copy = await self.services.read_service.copy_of(run_id)
        except SECopyNotFoundError:
            self.logger.warning("Answered 404 for the status of run %s.", run_id)
            return self.problems.problem(status.HTTP_404_NOT_FOUND, "The copy was not found.", ["run_id"])
        self.logger.debug("Answered the status of run %s.", run_id)
        return self.summary_of(copy)

    async def mcp_config(self, run_id: str, request: Request) -> JSONResponse:
        """Answer ``GET /v1/copies/{run_id}/mcp-config``: give the file ``claude --mcp-config`` reads.

        Args:
            run_id (str): The run.
            request (Request): The request, whose base address is the one of the MCP server.

        Returns:
            JSONResponse: The configuration with 200, or a problem with 404 or 409 when the copy is not ready.
        """
        try:
            copy = await self.services.read_service.copy_of(run_id)
        except SECopyNotFoundError:
            self.logger.warning("Answered 404 for the MCP configuration of run %s.", run_id)
            return self.problems.problem(status.HTTP_404_NOT_FOUND, "The copy was not found.", ["run_id"])
        if copy.state is not CopyState.READY:
            self.logger.warning("Answered 409 for the MCP configuration of run %s.", run_id)
            return self.problems.problem(status.HTTP_409_CONFLICT, "The copy is not ready.", [])
        entry = McpServerEntry(
            type=McpServerEntry.TYPE_HTTP,
            url=f"{request.base_url}{self.MCP_PATH}",
            headers={self.RUN_HEADER: run_id},
        )
        config = McpConfig(mcpServers={self.SERVER_NAME: entry})
        self.logger.info("Answered the MCP configuration of run %s.", run_id)
        return JSONResponse(status_code=status.HTTP_200_OK, content=config.model_dump(mode="json", by_alias=True))
