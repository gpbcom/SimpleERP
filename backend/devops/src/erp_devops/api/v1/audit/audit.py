from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Optional

# Third-party imports
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import ValidationError

# First-party imports
from erp_devops.api.dependencies import get_audit_service, get_logger
from erp_devops.service.platform.audit import AuditService
from erp_models.schema.requests.platform.audit_query.audit_query import AuditQuery
from erp_models.schema.requests.platform.audit_query.exceptions import SEInvalidAuditQueryException
from erp_models.schema.responses.platform.audit_page.audit_page import AuditPage

router = APIRouter(prefix="/v1/audit", tags=["Audit"])


@router.get("", status_code=status.HTTP_200_OK, response_model=AuditPage, summary="List the audit trail of the agents")
async def list_audit(
    service: Annotated[AuditService, Depends(get_audit_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    kind: Optional[str] = None,
    request: Optional[int] = None,
    run_id: Optional[str] = None,
    since: Optional[str] = None,
    until: Optional[str] = None,
    offset: int = 0,
    limit: int = 50,
) -> AuditPage:
    """Answer ``GET /v1/audit``: one page of the audit trail, filtered and paged on the server (UC-F25-17).

    \f

    Args:
        service (AuditService): Gives the pages of the audit trail.
        logger (Logger): Logger instance.
        kind (Optional[str]): Keep only the entries of this kind.
        request (Optional[int]): Keep only the entries of this request.
        run_id (Optional[str]): Keep only the entries of this agent run.
        since (Optional[str]): Keep only the entries from this ISO 8601 date on.
        until (Optional[str]): Keep only the entries up to this ISO 8601 date.
        offset (int): How many entries to skip.
        limit (int): How many entries a page holds.

    Returns:
        AuditPage: The entries that match, with the total of the matches.

    Raises:
        HTTPException: With status 422, when the query is invalid.

    Notes:
        - The endpoint holds no business rule: ``AuditQuery`` validates the filters and the page.
        - **A query that ``AuditQuery`` refuses is answered with a 422 problem**, and nothing is read.
    """
    try:
        query = AuditQuery.model_validate(
            {
                "kind": kind,
                "request": request,
                "run_id": run_id,
                "since": since,
                "until": until,
                "offset": offset,
                "limit": limit,
            }
        )
    except (SEInvalidAuditQueryException, ValidationError) as error:
        logger.error("Refused an invalid audit query: %s.", type(error).__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(error)) from error
    page = await service.list(query)
    logger.info("Answered an audit page of %d entries.", len(page.entries))
    return page
