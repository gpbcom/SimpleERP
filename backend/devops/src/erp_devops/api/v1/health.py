from __future__ import annotations

# Standard library imports
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, status

# First-party imports
from erp_devops.api.dependencies import get_health_service
from erp_devops.models.service_health.service_health import ServiceHealth
from erp_devops.service.health.health import HealthService
from erp_devops.service.read.exceptions.read_errors import SEReadNotFoundError

router = APIRouter(prefix="/v1/health", tags=["Health"])


@router.get("", status_code=status.HTTP_200_OK, response_model=ServiceHealth)
async def health(service: Annotated[HealthService, Depends(get_health_service)]) -> ServiceHealth:
    """Answer ``GET /v1/health``.

    \f

    Args:
        service (HealthService): Answers the health.

    Returns:
        ServiceHealth: The health of the service.

    Raises:
        SEReadNotFoundError: When the service answers nothing, which never happens.
    """
    result = await service.get(None)
    if result is None:
        raise SEReadNotFoundError("The health does not exist.")
    return result
