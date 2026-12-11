from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, status

# First-party imports
from erp_devops.api.dependencies import get_audit_query, get_audit_service, get_logger
from erp_devops.service.platform.audit import AuditService
from erp_models.schema.requests.platform.audit.query import AuditQuery
from erp_models.schema.responses.platform.audit.page import AuditPage

router = APIRouter(prefix="/v1/audit", tags=["audit"])


@router.get("", status_code=status.HTTP_200_OK, response_model=AuditPage, summary="List the audit trail of the agents")
async def list_audit(
    service: Annotated[AuditService, Depends(get_audit_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    query: Annotated[AuditQuery, Depends(get_audit_query)],
) -> AuditPage:
    """Answer ``GET /v1/audit``: one page of the audit trail, filtered and paged on the server (UC-F25-17).

    \f

    Args:
        service (AuditService): Gives the pages of the audit trail.
        logger (Logger): Logger instance.
        query (AuditQuery): The filters and the page, validated by the dependency.

    Returns:
        AuditPage: The entries that match, with the total of the matches.

    Raises:
        HTTPException: With status 422, when the query is invalid.

    Notes:
        - The endpoint holds no business rule: ``AuditQuery`` validates the filters and the page.
        - **A query that ``AuditQuery`` refuses is answered with a 422 problem**, and nothing is read.
    """
    logger.info("Start listing the audit trail.")
    page = await service.list(query)
    logger.info("Answered an audit page of %d entries.", len(page.entries))
    return page
