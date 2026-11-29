from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Optional

# Third-party imports
from fastapi import FastAPI

# First-party imports
from erp_devops.api.http.app_lifespan import AppLifespan
from erp_devops.api.http.health_router import HealthRouter
from erp_devops.api.http.intake_router import IntakeRouter
from erp_devops.api.http.reads.read_problem_handler import ReadProblemHandler
from erp_devops.api.http.reads.request_router import RequestRouter
from erp_devops.api.http.reads.user_feature_router import UserFeatureRouter
from erp_devops.api.http.reads.user_ticket_router import UserTicketRouter
from erp_devops.models.config.devops_config import DevopsConfig
from erp_devops.service.health.health_service import HealthService
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.service.reads.issue_reader import IssueReader
from erp_devops.service.reads.request_reader import RequestReader


class AppBuilder:
    """Assemble the FastAPI application: its lifespan and its versioned routers.

    Attributes:
        API_PREFIX (ClassVar[str]): The prefix of every router.
        ERROR_CODES_FILE (ClassVar[str]): The error code catalogue, beside the other catalogues.
        SERVICE_ROOT (ClassVar[Path]): The folder of the service, which holds ``conf/``.
        config (DevopsConfig): The validated configuration.
        logger (Logger): Logger instance.

    Notes:
        - A relative catalogue path is read from the working folder, as ``conf/app.yaml`` is. **When the working
          folder has no such file, the service folder answers instead**, so that the application also builds when a
          test runner starts from the repository root.
    """

    API_PREFIX: ClassVar[str] = "/v1"
    ERROR_CODES_FILE: ClassVar[str] = "error_codes.yaml"
    SERVICE_ROOT: ClassVar[Path] = Path(__file__).resolve().parents[4]

    def __init__(self, config: DevopsConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the builder.

        Args:
            config (DevopsConfig): The validated configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _locate(self, path: Path) -> Path:
        """Find a catalogue from the working folder, then from the service folder.

        Args:
            path (Path): The configured path.

        Returns:
            Path: The path that exists, or the configured one when neither does.
        """
        if path.is_absolute() or path.exists():
            return path
        fallback = self.SERVICE_ROOT / path
        if fallback.exists():
            self.logger.debug("Read the catalogue %s from the service folder.", path)
            return fallback
        return path

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(self) -> FastAPI:
        """Build a new application.

        Returns:
            FastAPI: The application, with its lifespan, its problem handlers and its routers under ``/v1``.
        """
        self.logger.debug("Building the application.")
        application = FastAPI(title="SimpleERP devops", lifespan=AppLifespan(self.logger))
        health = HealthRouter(HealthService(self.logger), self.logger)
        application.include_router(health.router, prefix=self.API_PREFIX)
        sanitiser_path = self._locate(self.config.intake.sanitiser_catalog_path)
        intake = self.config.intake.model_copy(
            update={
                "sanitiser_catalog_path": sanitiser_path,
                "security_terms_path": self._locate(self.config.intake.security_terms_path),
            }
        )
        ReadProblemHandler(sanitiser_path.parent / self.ERROR_CODES_FILE, self.logger).register(application)
        service = IntakeService.from_config(intake, self.config.github, self.logger)
        application.include_router(IntakeRouter(service, self.logger).router, prefix=self.API_PREFIX)
        requests = RequestReader.from_config(intake, self.logger)
        issues = IssueReader.from_config(intake, self.config.github, self.logger)
        application.include_router(RequestRouter(requests, self.logger).router, prefix=self.API_PREFIX)
        application.include_router(UserFeatureRouter(issues, self.logger).router, prefix=self.API_PREFIX)
        application.include_router(UserTicketRouter(issues, requests, self.logger).router, prefix=self.API_PREFIX)
        self.logger.info("Built the application with the router prefix %s.", self.API_PREFIX)
        return application
