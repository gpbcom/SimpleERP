from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict

# Third-party imports
from fastapi import APIRouter, Body, Depends, Request
from fastapi.responses import JSONResponse
from pydantic import JsonValue

# First-party imports
from erp_devops.api.dependencies import get_copy_service, get_logger
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.exceptions import (
    SECopyNotFoundError,
    SECopyReadRefusedError,
    SECopyRefreshFailedError,
)
from erp_models.configuration.agent.mcp_config.mcp_config import McpConfig
from erp_models.configuration.agent.mcp_server_entry.mcp_server_entry import McpServerEntry
from erp_models.schema.requests.copy.refresh.refresh import RefreshRequest
from erp_models.schema.responses.copy.summary.enums import CopyState
from erp_models.schema.responses.copy.summary.summary import CopySummary

router = APIRouter(prefix="/v1/copies", tags=["copies"])


@router.post("", summary="Refresh the masked copy of a run.")
async def refresh(
    payload: Annotated[Dict[str, JsonValue], Body(description="The company and run to copy.")],
    copies: Annotated[CopyService, Depends(get_copy_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/copies``: refresh the copy of a company for a run (D442, BR-F25-04, REQ-T09-07).

    \f

    Args:
        payload (Dict[str, JsonValue]): The body, validated here with ``RefreshRequest``.
        copies (CopyService): Refreshes, reads and audits the copies.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The summary with 200.

    Raises:
        SECopyNotFoundError: If the company has no data to copy, answered 404 by the problem handler.
        SECopyRefreshFailedError: If the copy could not be refreshed, answered 502 by the problem handler.

    Notes:
        The body is validated inside the endpoint, so that a model exception is a 422 and never a 500.
    """
    refresh_request = RefreshRequest.model_validate(payload)
    job = copies.refresh_factory(refresh_request.run_id, refresh_request.company_id).create()
    try:
        await job.execute()
    except SECopyRefreshFailedError as error:
        if type(error.__cause__).__name__ == "SECompanySourceNotFoundError":
            logger.error("Answered 404 for the refresh of run %s.", refresh_request.run_id)
            raise SECopyNotFoundError(f"Company not found: {refresh_request.company_id!r}.") from error
        logger.error("Answered 502 for the refresh of run %s.", refresh_request.run_id)
        raise
    if job.copy is None:
        logger.error("Answered 502 for the refresh of run %s, which saved no copy.", refresh_request.run_id)
        raise SECopyRefreshFailedError(f"Refresh failed: run {refresh_request.run_id!r} saved no copy.")
    summary = CopySummary(
        run_id=job.copy.run_id,
        company_id=job.copy.company_id,
        state=job.copy.state,
        refreshed_at=job.copy.refreshed_at,
    )
    logger.info("Answered the refresh of run %s as %s.", refresh_request.run_id, job.state.value)
    return JSONResponse(content=summary.model_dump(mode="json"))


@router.get("/{run_id}", summary="Give the state of a copy.")
async def status(
    run_id: str,
    copies: Annotated[CopyService, Depends(get_copy_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``GET /v1/copies/{run_id}``: give the summary of a copy.

    \f

    Args:
        run_id (str): The run.
        copies (CopyService): Refreshes, reads and audits the copies.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The summary with 200.
    """
    copy = await copies.copy_of(run_id)
    summary = CopySummary(
        run_id=copy.run_id, company_id=copy.company_id, state=copy.state, refreshed_at=copy.refreshed_at
    )
    logger.info("Answered the status of run %s.", run_id)
    return JSONResponse(content=summary.model_dump(mode="json"))


@router.get("/{run_id}/mcp-config", summary="Give the MCP configuration of a copy.")
async def mcp_config(
    run_id: str,
    request: Request,
    copies: Annotated[CopyService, Depends(get_copy_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``GET /v1/copies/{run_id}/mcp-config``: give the file ``claude --mcp-config`` reads.

    \f

    Args:
        run_id (str): The run.
        request (Request): The request, whose base address is the one of the MCP server.
        copies (CopyService): Refreshes, reads and audits the copies.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The configuration with 200.

    Raises:
        SECopyReadRefusedError: If the copy is not ready, answered 409 by the problem handler.
    """
    copy = await copies.copy_of(run_id)
    if copy.state is not CopyState.READY:
        logger.error("Answered 409 for the MCP configuration of run %s.", run_id)
        raise SECopyReadRefusedError(f"Copy not ready: run {run_id!r}.")
    entry = McpServerEntry(
        type=McpServerEntry.TYPE_HTTP,
        url=f"{request.base_url}mcp/",
        headers={"X-SimpleERP-Run": run_id},
    )
    config = McpConfig(mcpServers={"simpleerp-copy": entry})
    logger.info("Answered the MCP configuration of run %s.", run_id)
    return JSONResponse(content=config.model_dump(mode="json", by_alias=True))
