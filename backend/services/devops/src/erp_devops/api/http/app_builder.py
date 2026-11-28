from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Optional

# Third-party imports
from fastapi import FastAPI

# First-party imports
from erp_devops.api.http.app_lifespan import AppLifespan
from erp_devops.api.http.health_router import HealthRouter
from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.service.health.health_service import HealthService


class AppBuilder:
    """Assemble the FastAPI application: its lifespan and its versioned routers.

    Attributes:
        API_PREFIX (ClassVar[str]): The prefix of every router.
        config (DevopsConfig): The validated configuration.
        logger (Logger): Logger instance.
    """

    API_PREFIX: ClassVar[str] = "/v1"

    def __init__(self, config: DevopsConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the builder.

        Args:
            config (DevopsConfig): The validated configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(self) -> FastAPI:
        """Build a new application.

        Returns:
            FastAPI: The application, with its lifespan and the health router under ``/v1``.
        """
        self.logger.debug("Building the application.")
        application = FastAPI(title="SimpleERP devops", lifespan=AppLifespan(self.logger))
        health = HealthRouter(HealthService(self.logger), self.logger)
        application.include_router(health.router, prefix=self.API_PREFIX)
        self.logger.info("Built the application with the router prefix %s.", self.API_PREFIX)
        return application
