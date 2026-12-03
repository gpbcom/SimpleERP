from __future__ import annotations

# Standard library imports
from asyncio import run
from concurrent.futures import ThreadPoolExecutor
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from fastapi import FastAPI

# First-party imports
from erp_devops.api.app_lifespan import AppLifespan
from erp_devops.api.copy_mcp_servers.copy_mcp_server import CopyMcpServer
from erp_devops.api.exception_handlers.run_problem_handler import RunProblemHandler
from erp_devops.api.v1.audit.audit_router import router as audit_router
from erp_devops.api.v1.budgets.budgets_router import BudgetsRouter
from erp_devops.api.v1.copies.copy_router import CopiesRouter
from erp_devops.api.v1.costs.costs_router import CostsRouter
from erp_devops.api.v1.devops_agent_rights.devops_agent_rights_router import router as agent_rights_router
from erp_devops.api.v1.devops_agent_runs.devops_agent_run_router import router as agent_run_router
from erp_devops.api.v1.health import router as health_router
from erp_devops.api.v1.quality.quality_router import QualityRouter
from erp_devops.api.v1.requests.requests import router as requests_router
from erp_devops.api.v1.user_features.user_features import router as user_features_router
from erp_devops.api.v1.user_tickets.user_tickets import router as user_tickets_router
from erp_devops.models.devops_configs.devops_config import DevopsConfig
from erp_devops.service.assemblies.budget_services import BudgetServices
from erp_devops.service.assemblies.copy_services import CopyServices
from erp_devops.service.audit.audit import AuditService
from erp_devops.service.configuration.configuration import ConfigurationService
from erp_devops.service.devops_agent_rights.devops_agent_rights import DevopsAgentRightsService
from erp_devops.service.devops_agent_run.devops_agent_run import DevopsAgentRunService
from erp_devops.service.devops_config.exceptions.devops_config_errors import SEDevopsConfigInvalidError
from erp_devops.service.health.health import HealthService
from erp_devops.service.log.log import LogService
from erp_devops.service.request.request import RequestService
from erp_devops.service.ticket_draft.ticket_draft import TicketDraftService
from erp_devops.service.user_feature.user_feature import UserFeatureService
from erp_devops.service.user_ticket.user_ticket import UserTicketService


class AppFactory:
    """Build the FastAPI application that uvicorn serves: its services, its routers, its handlers and its lifespan.

    Attributes:
        SERVICE (ClassVar[str]): The name of the service.
        TITLE (ClassVar[str]): The title of the application, in its OpenAPI document.
        CONFIG_PATH (ClassVar[str]): The configuration file, relative to the working folder.
        LOGGER_PATH (ClassVar[str]): The logging file, relative to the working folder.
        ERROR_CODES_FILE (ClassVar[str]): The error code catalogue, beside the other catalogues.
        SERVICE_ROOT (ClassVar[Path]): The folder of the service, which holds ``conf/``.
        TAGS (ClassVar[List[Dict[str, str]]]): The metadata of the tags of the routers, in the OpenAPI document.
        config (DevopsConfig): The validated configuration.
        logger (Logger): Logger instance.

    Notes:
        - **An invalid configuration raises before the application exists**, so uvicorn exits with a failure and
          never listens.
        - The services are built once, here, and stored on ``app.state``: the providers of
          ``api/dependencies.py`` hand them to the endpoints of ``api/v1/``.
        - The agent services (runs, rights and audit, UC-F25-17 and BR-F25-11) are built from the store's
          configuration, each with its own repositories on the store's files, so that ``api`` never imports
          ``storage``.
        - A relative catalogue path is read from the working folder, as ``conf/app.yaml`` is. **When the working
          folder has no such file, the service folder answers instead**, so that the application also builds when a
          test runner starts from the repository root.
    """

    SERVICE: ClassVar[str] = "devops"
    TITLE: ClassVar[str] = "SimpleERP devops"
    CONFIG_PATH: ClassVar[str] = "conf/app.yaml"
    LOGGER_PATH: ClassVar[str] = "conf/logger.yaml"
    ERROR_CODES_FILE: ClassVar[str] = "error_codes.yaml"
    SERVICE_ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]
    TAGS: ClassVar[List[Dict[str, str]]] = [
        {"name": "Health", "description": "Whether the service is alive."},
        {"name": "Intake requests", "description": "The bug or feature requests of the customers (E-F25-01)."},
        {"name": "User features", "description": "The USER features filed on GitHub (E-F25-02)."},
        {"name": "User tickets", "description": "The USER tickets filed on GitHub and their draft (E-F25-03)."},
        {"name": "Agent runs", "description": "The runs of the agents and the reads they ask (BR-F25-11)."},
        {"name": "agent-rights", "description": "The rights of the agents (UC-F25-17)."},
        {"name": "Audit", "description": "The audit trail of the agents (UC-F25-17)."},
        {"name": "Copies", "description": "The masked copies of a company for a run (D442, BR-F25-04)."},
        {"name": "Costs", "description": "What the requests cost the agents (UC-F25-18)."},
        {"name": "Budgets", "description": "The budgets of the requests, run admission and notices (D398)."},
        {"name": "Quality", "description": "The quality of the agents' work (UC-F25-19)."},
    ]

    def __init__(self, config: DevopsConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the factory.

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

    @classmethod
    def _load(cls, logger: Logger) -> DevopsConfig:
        """Read the configuration on an event loop of its own, in a worker thread.

        Args:
            logger (Logger): Logger instance.

        Returns:
            DevopsConfig: The validated configuration.

        Raises:
            SEDevopsConfigInvalidError: If the configuration file is invalid, or answers nothing.

        Notes:
            uvicorn calls the factory inside its own running event loop, where ``asyncio.run`` cannot start, so the
            read runs on a private loop in a worker thread.
        """
        service = ConfigurationService(Path(cls.CONFIG_PATH), logger=logger)
        with ThreadPoolExecutor(max_workers=1) as executor:
            config = executor.submit(run, service.get(None)).result()
        if config is None:
            logger.error("The configuration service answered nothing.")
            raise SEDevopsConfigInvalidError(f"Invalid configuration file: {cls.CONFIG_PATH!r}.")
        return config

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(self) -> FastAPI:
        """Build a new application from the configuration.

        Returns:
            FastAPI: The application, with its lifespan, its services on ``app.state``, its problem handlers and its
                routers under ``/v1``.
        """
        self.logger.debug("Building the application.")
        copies = self.config.copies.model_copy(
            update={"masking_catalog_path": self._locate(self.config.copies.masking_catalog_path)}
        )
        services = CopyServices(copies, self.logger)
        mcp_server = CopyMcpServer(services.read_service, self.logger)
        application = FastAPI(title=self.TITLE, lifespan=AppLifespan(mcp_server, self.logger), openapi_tags=self.TAGS)
        sanitiser_path = self._locate(self.config.intake.sanitiser_catalog_path)
        intake = self.config.intake.model_copy(
            update={
                "sanitiser_catalog_path": sanitiser_path,
                "security_terms_path": self._locate(self.config.intake.security_terms_path),
            }
        )
        application.state.logger = self.logger
        application.state.health_service = HealthService(self.logger)
        github = self.config.github
        application.state.request_service = RequestService(intake, github, logger=self.logger)
        application.state.user_ticket_service = UserTicketService(intake, github, logger=self.logger)
        application.state.user_feature_service = UserFeatureService(intake, github, logger=self.logger)
        application.state.ticket_draft_service = TicketDraftService(intake, logger=self.logger)
        RunProblemHandler(sanitiser_path.parent / self.ERROR_CODES_FILE, self.logger).register(application)
        store = self.config.store
        application.state.audit_service = AuditService(store, logger=self.logger)
        application.state.agent_rights_service = DevopsAgentRightsService(store, logger=self.logger)
        application.state.agent_run_service = DevopsAgentRunService(store, logger=self.logger)
        budgets = BudgetServices(store, self.config.budgets, self.config.quality, self.logger)
        application.state.budget_service = budgets.budget_service
        routers = (
            health_router,
            requests_router,
            user_features_router,
            user_tickets_router,
            agent_run_router,
            agent_rights_router,
            audit_router,
        )
        for router in routers:
            application.include_router(router)
        application.include_router(CopiesRouter(services, self.logger).router)
        application.include_router(CostsRouter(budgets.cost_service, self.logger).router)
        application.include_router(BudgetsRouter(budgets.budget_service, budgets.admission_service, self.logger).router)
        application.include_router(QualityRouter(budgets.quality_service, self.logger).router)
        application.mount("/mcp", mcp_server.asgi_app())
        self.logger.info("Built the application with %d routers and the MCP server.", len(routers) + 4)
        return application

    @classmethod
    def create(cls) -> FastAPI:
        """Configure the logging, load the configuration and build the application.

        Returns:
            FastAPI: The application.

        Raises:
            SELoggingConfigInvalidError: If the logging file is invalid.
            SEDevopsConfigInvalidError: If the configuration file is invalid.
        """
        LogService(Path(cls.LOGGER_PATH)).configure()
        logger = getLogger(cls.SERVICE)
        logger.debug("Creating the application of the %s service.", cls.SERVICE)
        config = cls._load(logger)
        application = cls(config, logger).build()
        logger.info("Created the application of the %s service.", cls.SERVICE)
        return application
