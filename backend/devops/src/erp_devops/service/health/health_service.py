from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.models.health.enums import ServiceHealthState
from erp_devops.models.health.service_health import ServiceHealth


class HealthService:
    """Answer the health of the service.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def check(self) -> ServiceHealth:
        """Check the service.

        Returns:
            ServiceHealth: The health, with the status ``OK``.
        """
        self.logger.debug("Checking the health of the service.")
        return ServiceHealth(status=ServiceHealthState.OK)
