from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Body, Depends, Request

# First-party imports
from erp_devops.api.dependencies import get_copy_service, get_logger, get_run_id
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import (
    SECopyNotFoundError,
    SECopyReadRefusedError,
    SECopyRefreshFailedError,
)
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.copy.refresh import RefreshRequest
from erp_models.schema.responses.copy.enums import CopyState
from erp_models.schema.responses.copy.mcp.config import McpConfig
from erp_models.schema.responses.copy.mcp.server_entry import McpServerEntry
from erp_models.schema.responses.copy.summary import CopySummary

router = APIRouter(prefix="/v1/copies", tags=["copies"])


@router.post("", summary="Refresh the masked copy of a run.")
async def refresh(
    payload: Annotated[RefreshRequest, Body(description="The company and run to copy.")],
    copies: Annotated[CopyService, Depends(get_copy_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> CopySummary:
    """Answer ``POST /v1/copies``: refresh the copy of a company for a run (D442, BR-F25-04, REQ-T09-07).

    \f

    Args:
        payload (RefreshRequest): The body, validated by FastAPI before the endpoint runs.
        copies (CopyService): Refreshes, reads and audits the copies.
        logger (Logger): Logger instance.

    Returns:
        CopySummary: The summary.

    Raises:
        SECopyNotFoundError: If the company has no data to copy, answered 404 by the problem handler.
        SECopyRefreshFailedError: If the copy could not be refreshed, answered 502 by the problem handler.
    """
    logger.info("Start refreshing the copy of run %s.", payload.run_id.value)
    refresh_request = payload
    job = copies.refresh_factory(refresh_request.run_id, refresh_request.company_id).create()
    try:
        await job.execute()
    except SECopyRefreshFailedError as error:
        if type(error.__cause__).__name__ == "SECompanySourceNotFoundError":
            logger.error("Answered 404 for the refresh of run %s.", refresh_request.run_id)
            raise SECopyNotFoundError(f"Company not found: {refresh_request.company_id.value!r}.") from error
        logger.error("Answered 502 for the refresh of run %s.", refresh_request.run_id)
        raise
    if job.copy is None:
        logger.error("Answered 502 for the refresh of run %s, which saved no copy.", refresh_request.run_id)
        raise SECopyRefreshFailedError(f"Refresh failed: run {refresh_request.run_id.value!r} saved no copy.")
    summary = CopySummary(
        run_id=job.copy.run_id,
        company_id=job.copy.company_id,
        state=job.copy.state,
        refreshed_at=job.copy.refreshed_at,
    )
    logger.info("Answered the refresh of run %s as %s.", refresh_request.run_id, job.state.value)
    return summary


@router.get("/{run_id}", summary="Give the state of a copy.")
async def status(
    run_id: Annotated[RecordId, Depends(get_run_id)],
    copies: Annotated[CopyService, Depends(get_copy_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> CopySummary:
    """Answer ``GET /v1/copies/{run_id}``: give the summary of a copy.

    \f

    Args:
        run_id (RecordId): The run.
        copies (CopyService): Refreshes, reads and audits the copies.
        logger (Logger): Logger instance.

    Returns:
        CopySummary: The summary.
    """
    logger.info("Start giving the status of run %s.", run_id.value)
    copy = await copies.copy_of(run_id)
    summary = CopySummary(
        run_id=copy.run_id, company_id=copy.company_id, state=copy.state, refreshed_at=copy.refreshed_at
    )
    logger.info("Answered the status of run %s.", run_id)
    return summary


@router.get(
    "/{run_id}/mcp-config",
    summary="Give the MCP configuration of a copy.",
    response_model_by_alias=True,
)
async def mcp_config(
    run_id: Annotated[RecordId, Depends(get_run_id)],
    request: Request,
    copies: Annotated[CopyService, Depends(get_copy_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> McpConfig:
    """Answer ``GET /v1/copies/{run_id}/mcp-config``: give the file ``claude --mcp-config`` reads.

    \f

    Args:
        run_id (RecordId): The run.
        request (Request): The request, whose base address is the one of the MCP server.
        copies (CopyService): Refreshes, reads and audits the copies.
        logger (Logger): Logger instance.

    Returns:
        McpConfig: The configuration, serialised by alias as ``mcpServers``.

    Raises:
        SECopyReadRefusedError: If the copy is not ready, answered 409 by the problem handler.
    """
    logger.info("Start giving the MCP configuration of run %s.", run_id.value)
    copy = await copies.copy_of(run_id)
    if copy.state is not CopyState.READY:
        logger.error("Answered 409 for the MCP configuration of run %s.", run_id)
        raise SECopyReadRefusedError(f"Copy not ready: run {run_id.value!r}.")
    entry = McpServerEntry(
        type=McpServerEntry.TYPE_HTTP,
        url=f"{request.base_url}mcp/",
        headers={"X-SimpleERP-Run": run_id.value},
    )
    config = McpConfig(mcpServers={"simpleerp-copy": entry})
    logger.info("Answered the MCP configuration of run %s.", run_id)
    return config
