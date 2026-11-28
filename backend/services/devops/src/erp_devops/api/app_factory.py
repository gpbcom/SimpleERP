from __future__ import annotations

# Standard library imports
from logging import getLogger
from pathlib import Path
from typing import ClassVar

# Third-party imports
from fastapi import FastAPI

# First-party imports
from erp_devops.api.http.app_builder import AppBuilder
from erp_devops.service.config.config_service import ConfigService
from erp_devops.service.logs.logging_service import LoggingService


class AppFactory:
    """Build the FastAPI application that uvicorn serves.

    Attributes:
        SERVICE (ClassVar[str]): The name of the service.
        CONFIG_PATH (ClassVar[str]): The configuration file, relative to the working folder.
        LOGGER_PATH (ClassVar[str]): The logging file, relative to the working folder.

    Notes:
        - **An invalid configuration raises before the application exists**, so uvicorn exits with a failure and
          never listens.
    """

    SERVICE: ClassVar[str] = "devops"
    CONFIG_PATH: ClassVar[str] = "conf/app.yaml"
    LOGGER_PATH: ClassVar[str] = "conf/logger.yaml"

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def create(cls) -> FastAPI:
        """Configure the logging, load the configuration and build the application.

        Returns:
            FastAPI: The application.

        Raises:
            SELoggingConfigInvalidError: If the logging file is invalid.
            SEDevopsConfigInvalidError: If the configuration file is invalid.
        """
        LoggingService(Path(cls.LOGGER_PATH)).configure()
        logger = getLogger(cls.SERVICE)
        logger.debug("Creating the application of the %s service.", cls.SERVICE)
        config = ConfigService(Path(cls.CONFIG_PATH), logger).load()
        application = AppBuilder(config, logger).build()
        logger.info("Created the application of the %s service.", cls.SERVICE)
        return application
