from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Query

# First-party imports
from erp_devops.api.dependencies import get_logger, get_quality_service
from erp_devops.api.middlewares.role import RoleGuard
from erp_devops.service.agent.quality import QualityService
from erp_models.schema.responses.agent.quality.summary import QualitySummary

router = APIRouter(prefix="/v1/quality", tags=["quality"], dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER,)))])


@router.get("", summary="Give the quality of the agents' work.")
async def report(
    period_from: Annotated[datetime, Query(alias="from", description="The start of the period, included.")],
    period_to: Annotated[datetime, Query(alias="to", description="The end of the period, excluded.")],
    quality: Annotated[QualityService, Depends(get_quality_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> QualitySummary:
    """Give the key figures of a period, overall and per kind (UC-F25-19, S-F25-19).

    Only the maintainer reads the quality. A date without a time zone is read as UTC.

    \f

    Args:
        period_from (datetime): The start of the period, included.
        period_to (datetime): The end of the period, excluded.
        quality (QualityService): Builds the report.
        logger (Logger): Logger instance.

    Returns:
        QualitySummary: The figures, the figures per kind, ``enough`` and its message.
    """
    logger.info("Start reporting the quality from %s to %s.", period_from, period_to)
    start = period_from
    end = period_to
    if start.tzinfo is None:
        logger.debug("Read the start of the period as UTC.")
        start = start.replace(tzinfo=UTC)
    if end.tzinfo is None:
        logger.debug("Read the end of the period as UTC.")
        end = end.replace(tzinfo=UTC)
    result = await quality.report(start, end)
    logger.info("Answered the quality report of a period.")
    return QualitySummary.from_report(result)
