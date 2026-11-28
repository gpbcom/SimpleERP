from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# Third-party imports
from fastapi import APIRouter

# First-party imports
from erp_devops.models.health.service_health import ServiceHealth
from erp_devops.service.health.health_service import HealthService


class HealthRouter:
    """The health route of the service.

    Attributes:
        service (HealthService): Answers the health.
        logger (Logger): Logger instance.
        router (APIRouter): The router, with ``GET /health``.
    """

    def __init__(self, service: HealthService, logger: Optional[Logger] = None) -> None:
        """Initialise the router.

        Args:
            service (HealthService): Answers the health.
            logger (Optional[Logger]): Logger instance.
        """
        self.service = service
        self.logger = logger if logger else getLogger(__name__)
        self.router = APIRouter()
        self.router.add_api_route("/health", self.health, methods=["GET"], response_model=ServiceHealth)

    ############################
    # Publicly Exposed Methods #
    ############################

    def health(self) -> ServiceHealth:
        """Answer ``GET /health``.

        Returns:
            ServiceHealth: The health of the service.
        """
        return self.service.check()
