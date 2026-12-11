from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, HTTPException, status

# First-party imports
from erp_models.schema.responses.platform.health.status import HealthStatus
from erp_platform.api.dependencies import get_health_service, get_logger
from erp_platform.service.health.health import HealthService

router = APIRouter(prefix="/v1/health", tags=["health"])


@router.get("", status_code=status.HTTP_200_OK, response_model=HealthStatus)
async def get_health(
    service: Annotated[HealthService, Depends(get_health_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> HealthStatus:
    """Answer ``GET /v1/health``: the health check.

    \f

    Args:
        service (HealthService): Answers the health check.
        logger (Logger): Logger instance.

    Returns:
        HealthStatus: The status given by the health service.

    Raises:
        HTTPException: With the status 404 when the service has no status to give.
    """
    logger.info("Start GET /v1/health.")
    health = await service.get(None)
    if health is None:
        logger.error("Health has no status to answer.")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    logger.info("Health answered %s.", health.status.value)
    return health
