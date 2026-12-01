from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, status

# First-party imports
from erp_models.schema.responses.health.health_status import HealthStatus
from erp_platform.api.dependencies import get_health_service, get_logger
from erp_platform.service.health.health_service import HealthService

router = APIRouter(prefix="/v1/health", tags=["Health"])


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
    """
    health = service.check()
    logger.debug("Health answered %s.", health.status.value)
    return health
