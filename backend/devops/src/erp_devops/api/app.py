from __future__ import annotations

# Standard library imports
from asyncio import run
from concurrent.futures import ThreadPoolExecutor
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from fastapi import Depends, FastAPI

# First-party imports
from erp_devops.api.a2a_agent.a2a_agent import A2aAgent
from erp_devops.api.assistant_mcp_server.assistant_mcp_server import AssistantMcpServer
from erp_devops.api.copy_mcp_server.copy_mcp_server import CopyMcpServer
from erp_devops.api.dependencies import refuse_nul_text
from erp_devops.api.exception_handlers.run_problem import RunProblemHandler
from erp_devops.api.lifespan import AppLifespan
from erp_devops.api.request_context.request_context import RequestContextMiddleware
from erp_devops.api.request_context.request_context_error import RequestContextErrorHandler
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_devops.api.v1.agent.devops_agent import router as devops_agent_router
from erp_devops.api.v1.agent.quality import router as quality_router
from erp_devops.api.v1.copy.copy import router as copies_router
from erp_devops.api.v1.github.user.feature import router as user_features_router
from erp_devops.api.v1.github.user.ticket.ticket import router as user_tickets_router
from erp_devops.api.v1.github.vulnerability_case import router as vulnerability_cases_router
from erp_devops.api.v1.platform.audit import router as audit_router
from erp_devops.api.v1.platform.health import router as health_router
from erp_devops.api.v1.request.request import router as requests_router
from erp_devops.api.v1.request.status import router as status_router
from erp_devops.api.v1.request.vote import router as vote_router
from erp_devops.api.v1.spend.budget import router as budgets_router
from erp_devops.api.v1.spend.cost import router as costs_router
from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.quality import QualityService
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.factories.database_job import DatabaseJobFactory
from erp_devops.service.factories.vulnerability_deadline_alert_job import VulnerabilityDeadlineAlertJobFactory
from erp_devops.service.github.user.feature import UserFeatureService
from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.service.github.vulnerability_case import VulnerabilityCaseService
from erp_devops.service.platform.audit import AuditService
from erp_devops.service.platform.configuration import ConfigurationService
from erp_devops.service.platform.exceptions import SEConfigurationInvalidError
from erp_devops.service.platform.health import HealthService
from erp_devops.service.platform.log import LogService
from erp_devops.service.request.request import RequestService
from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_devops.service.runnables.async_runnable import AsyncRunnable
from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.configuration.platform.devops import DevOpsConfig


class AppFactory:
    """Build the FastAPI application that uvicorn serves: its services, its routers, its handlers and its lifespan.

    Attributes:
        SERVICE (ClassVar[str]): The name of the service.
        TITLE (ClassVar[str]): The title of the application, in its OpenAPI document.
        CONFIG_PATH (ClassVar[str]): The configuration file, relative to the working folder.
        LOGGER_PATH (ClassVar[str]): The logging file, relative to the working folder.
        ERROR_CODES_FILE (ClassVar[str]): The error code catalogue, beside the other catalogues.
        ASSISTANT_TOOLS_FILE (ClassVar[str]): The catalogue of the assistant tools, beside the other catalogues.
        ASSISTANT_MCP_PATH (ClassVar[str]): The path the assistant MCP server is mounted at.
        A2A_PATH (ClassVar[str]): The path the A2A agent is mounted at.
        SERVICE_ROOT (ClassVar[Path]): The folder of the service, which holds ``conf/``.
        TAGS (ClassVar[List[Dict[str, str]]]): The metadata of the tags of the routers, in the OpenAPI document.
        config (DevOpsConfig): The validated configuration.
        logger (Logger): Logger instance.

    Notes:
        - **An invalid configuration raises before the application exists**, so uvicorn exits with a failure and
          never listens.
        - The services are built once, here, and stored on ``app.state``: the providers of
          ``api/dependencies.py`` hand them to the endpoints of ``api/v1/``.
        - The copy, cost, quality and vulnerability-case services are built once and stored on ``app.state`` too.
          The copy service is shared with the copy MCP server, and the vulnerability-case service with the deadline
          alert job. **No router class is built**: each module of ``api/v1/`` holds a module-level ``router``.
        - The status and vote services are stored on ``app.state`` like the others, the vote service built on the
          status service.
        - **The request context middleware is mounted with ``application.add_middleware``**: it gives each request its
          identifier, company, feature and endpoint for the logs.
        - **The lifespan is set on the router after every router is included**, because ``include_router`` wraps it
          in a merged lifespan, so that ``app.router.lifespan_context`` is the ``AppLifespan`` itself.
        - **One ``ToolRunner`` over the application serves the assistant MCP server and the A2A agent**, mounted at
          ``/assistant/mcp`` and ``/a2a`` beside the copy server's ``/mcp``. No mount shadows another, and mounts are
          not in the OpenAPI document.
        - **The database job is first in the lifespan's jobs**, and its database is given to every service.
        - Each service builds its own repositories from the configuration section it is given (D581), so that
          ``api`` never imports ``storage``.
        - A relative catalogue path is read from the working folder, as ``conf/app.yaml`` is. **When the working
          folder has no such file, the service folder answers instead**, so that the application also builds when a
          test runner starts from the repository root.
    """

    SERVICE: ClassVar[str] = "devops"
    TITLE: ClassVar[str] = "SimpleERP devops"
    CONFIG_PATH: ClassVar[str] = "conf/app.yaml"
    LOGGER_PATH: ClassVar[str] = "conf/logger.yaml"
    ERROR_CODES_FILE: ClassVar[str] = "error-codes.yaml"
    ASSISTANT_TOOLS_FILE: ClassVar[str] = "assistant-tools.yaml"
    ASSISTANT_MCP_PATH: ClassVar[str] = "/assistant/mcp"
    A2A_PATH: ClassVar[str] = "/a2a"
    SERVICE_ROOT: ClassVar[Path] = Path(__file__).resolve().parents[3]
    TAGS: ClassVar[List[Dict[str, str]]] = [
        {"name": "health", "description": "Whether the service is alive."},
        {"name": "intake-requests", "description": "The bug or feature requests of the customers (E-F25-01)."},
        {"name": "user-features", "description": "The USER features filed on GitHub (E-F25-02)."},
        {"name": "user-tickets", "description": "The USER tickets filed on GitHub and their draft (E-F25-03)."},
        {"name": "agent-runs", "description": "The runs of the agents and the reads they ask (BR-F25-11)."},
        {"name": "agent-rights", "description": "The rights of the agents (UC-F25-17)."},
        {"name": "audit", "description": "The audit trail of the agents (UC-F25-17)."},
        {"name": "copies", "description": "The masked copies of a company for a run (D442, BR-F25-04)."},
        {"name": "costs", "description": "What the requests cost the agents (UC-F25-18)."},
        {"name": "budgets", "description": "The budgets of the requests, run admission and notices (D398)."},
        {"name": "quality", "description": "The quality of the agents' work (UC-F25-19)."},
        {"name": "request-statuses", "description": "Where the requests stand, their notices and the factory offer."},
        {"name": "request-votes", "description": "The declined requests that stay public as votes (UC-F25-24)."},
        {"name": "vulnerability-cases", "description": "The vulnerability cases handled under the CRA (UC-F25-22)."},
    ]

    def __init__(self, config: DevOpsConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the factory.

        Args:
            config (DevOpsConfig): The validated configuration.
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
            path (Path): The configured path, read as a path even when a copy of the configuration holds a text.

        Returns:
            Path: The path that exists, or the configured one when neither does.
        """
        path = Path(path)
        if path.is_absolute() or path.exists():
            return path
        fallback = self.SERVICE_ROOT / path
        if fallback.exists():
            self.logger.debug("Read the catalogue %s from the service folder.", path)
            return fallback
        return path

    @classmethod
    def _load(cls, logger: Logger) -> DevOpsConfig:
        """Read the configuration on an event loop of its own, in a worker thread.

        Args:
            logger (Logger): Logger instance.

        Returns:
            DevOpsConfig: The validated configuration.

        Raises:
            SEConfigurationInvalidError: If the configuration file is invalid, or answers nothing.

        Notes:
            uvicorn calls the factory inside its own running event loop, where ``asyncio.run`` cannot start, so the
            read runs on a private loop in a worker thread.
        """
        service = ConfigurationService(Path(cls.CONFIG_PATH))
        with ThreadPoolExecutor(max_workers=1) as executor:
            config = executor.submit(run, service.get(None)).result()
        if config is None:
            logger.error("The configuration service answered nothing.")
            raise SEConfigurationInvalidError(f"Invalid configuration file: {cls.CONFIG_PATH!r}.")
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
        database_job = DatabaseJobFactory(self.config.database, Path(self.config.intake.secrets_dir)).create()
        database = database_job.database
        copy_service = CopyService(copies, database)
        mcp_server = CopyMcpServer(copy_service)
        sanitiser_path = self._locate(self.config.intake.sanitiser_catalog_path)
        intake = self.config.intake.model_copy(
            update={
                "sanitiser_catalog_path": sanitiser_path,
                "security_terms_path": self._locate(self.config.intake.security_terms_path),
            }
        )
        github = self.config.github
        cases = VulnerabilityCaseService(self.config.vulnerability_cases, intake, github, database)
        interval_s = float(self.config.vulnerability_cases.alert_interval_s)
        jobs: List[AsyncRunnable] = [
            database_job,
            VulnerabilityDeadlineAlertJobFactory(cases, interval_s).create(),
        ]
        application = FastAPI(title=self.TITLE, openapi_tags=self.TAGS)
        application.state.logger = self.logger
        application.state.health_service = HealthService()
        application.state.request_service = RequestService(intake, github, self.config.triage_targets, database)
        application.state.user_ticket_service = UserTicketService(intake, github, database)
        application.state.user_feature_service = UserFeatureService(intake, github, database)
        RunProblemHandler(sanitiser_path.parent / self.ERROR_CODES_FILE).register(application)
        application.state.audit_service = AuditService(database)
        application.state.devops_agent_service = DevOpsAgentService(database)
        budget_service = BudgetService(self.config.budgets, database)
        application.state.budget_service = budget_service
        application.state.copy_service = copy_service
        application.state.cost_service = CostService(database)
        application.state.quality_service = QualityService(self.config.quality, database)
        application.state.vulnerability_case_service = cases
        request_status = self.config.request_status.model_copy(
            update={"notice_catalog_path": str(self._locate(Path(self.config.request_status.notice_catalog_path)))}
        )
        statuses = RequestStatusService(request_status, intake, database)
        application.state.request_status_service = statuses
        application.state.request_vote_service = RequestVoteService(request_status, intake, database, statuses=statuses)
        routers = (
            health_router,
            requests_router,
            user_features_router,
            user_tickets_router,
            devops_agent_router,
            audit_router,
            copies_router,
            costs_router,
            budgets_router,
            quality_router,
            status_router,
            vote_router,
            vulnerability_cases_router,
        )
        for router in routers:
            application.include_router(router)
        application.router.dependencies.append(Depends(refuse_nul_text))
        application.add_middleware(RequestContextMiddleware)
        application.add_exception_handler(Exception, RequestContextErrorHandler())
        catalog = AssistantToolCatalog.load(sanitiser_path.parent / self.ASSISTANT_TOOLS_FILE)
        runner = ToolRunner(application, catalog)
        assistant_server = AssistantMcpServer(runner)
        a2a_agent = A2aAgent(runner)
        application.router.lifespan_context = AppLifespan(mcp_server, jobs, [assistant_server, a2a_agent])
        application.mount("/mcp", mcp_server.asgi_app())
        application.mount(self.ASSISTANT_MCP_PATH, assistant_server.asgi_app())
        application.mount(self.A2A_PATH, a2a_agent.asgi_app())
        self.logger.info(
            "Built the application with %d routers, the MCP server of the copies, the assistant MCP server and the "
            "A2A agent.",
            len(routers),
        )
        return application

    @classmethod
    def create(cls) -> FastAPI:
        """Configure the logging, load the configuration and build the application.

        Returns:
            FastAPI: The application.

        Raises:
            SELoggingConfigInvalidError: If the logging file is invalid.
            SEConfigurationInvalidError: If the configuration file is invalid.
        """
        LogService(Path(cls.LOGGER_PATH)).configure()
        logger = getLogger(cls.SERVICE)
        logger.debug("Creating the application of the %s service.", cls.SERVICE)
        config = cls._load(logger)
        application = cls(config).build()
        logger.info("Created the application of the %s service.", cls.SERVICE)
        return application
