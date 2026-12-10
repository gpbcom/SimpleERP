from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, status

# First-party imports
from erp_devops.api.dependencies import get_health_service, get_logger
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.platform.health import HealthService
from erp_models.schema.responses.platform.health.status import HealthStatus

router = APIRouter(prefix="/v1/health", tags=["health"])


@router.get("", status_code=status.HTTP_200_OK, response_model=HealthStatus)
async def health(
    service: Annotated[HealthService, Depends(get_health_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> HealthStatus:
    """Answer ``GET /v1/health``.

    \f

    Args:
        service (HealthService): Answers the health.
        logger (Logger): Logger instance.

    Returns:
        HealthStatus: The health of the service.

    Raises:
        SEReadNotFoundError: When the service answers nothing, which never happens.
    """
    logger.info("Start answering the health of the service.")
    result = await service.get(None)
    if result is None:
        logger.error("The service answered no health.")
        raise SEReadNotFoundError("The health does not exist.")
    logger.info("Answered the health of the service.")
    return result
