from __future__ import annotations

# Standard library imports
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, cast

# Third-party imports
from fastapi import FastAPI
from starlette.types import ExceptionHandler

# First-party imports
import erp_context
from erp_config.loading.app_config_loader import AppConfigLoader
from erp_config.loading.environment_overrides import EnvironmentOverrides
from erp_context.api.company_context.company_context import CompanyContextMiddleware
from erp_context.api.operation_not_supported.operation_not_supported import (
    OperationNotSupportedHandler,
)
from erp_context.api.problem.problem_builder import ProblemBuilder
from erp_context.service.company_context.company_context import CompanyContextService
from erp_context.storage.request_context.request_context import RequestContextStore
from erp_logging.middlewares.request_context import RequestContextMiddleware
from erp_logging.middlewares.request_context_error import RequestContextErrorHandler
from erp_logging.setup.logging_setup import LoggingSetup
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.configuration.context import ContextConfig
from erp_models.configuration.platform.platform import PlatformConfig
from erp_models.errors.catalog import ErrorCatalog
from erp_models.errors.exceptions import SEInvalidErrorCatalogException
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.api.exception_handlers.problem import ProblemHandler
from erp_platform.api.v1.health.health import router as health_router
from erp_platform.service.contract.contract import ContractService
from erp_platform.service.health.health import HealthService
from erp_platform.service.problem.problem import ProblemService


class AppFactory:
    """Build the FastAPI application that uvicorn serves: its services, its routers, its handlers and its middleware.

    Attributes:
        SERVICE (str): The service tag written in every log record.
        CONFIG_PATH (str): The configuration file, relative to the working folder.
        LOGGER_PATH (str): The logger configuration file, relative to the working folder.
        ENV_PREFIX (str): The prefix of the environment variables that override the configuration.
        REFUSAL_CODES_FILE (str): The file name of the refusal catalogue of ``erp_context``.
        TAGS (List[Dict[str, str]]): The metadata of the tags of the routers, in the OpenAPI document.
        config (PlatformConfig): The platform configuration.
        logger (Logger): Logger instance.

    Notes:
        - uvicorn calls ``create`` through ``--factory``, so the service has no command line and no module-level
          application.
        - **An invalid configuration raises its own exception before the application exists**, so that uvicorn exits
          non-zero without serving. The loader logs the failure by type only, so no value reaches the logs.
        - The services (contract, health and problem) are built once, here, and stored on ``app.state``: the
          providers of ``api/dependencies.py`` hand them to the endpoints of ``api/v1/``.
        - **An unsupported operation answers 405 in problem+json**: ``OperationNotSupportedHandler`` of
          ``erp_context`` is registered for ``SEOperationNotSupportedError``, on the platform's error catalogue.
          It shares one ``CompanyContextService`` with the middleware.
        - **A request without a company is refused by the ``erp_context`` middleware**, with its own problem+json
          code. The paths of ``config.public_paths`` are left out through the middleware's own ``public_paths``.
        - **``RequestContextMiddleware`` of ``erp_logging`` is the outermost middleware**, added after the company
          one: it binds the request id, the company, the feature and the endpoint to every log record of the request,
          and its ``ContextConfig`` is built once and shared for the company header.
        - **An unexpected failure keeps its request id**: ``ServerErrorMiddleware`` runs outside the request middleware,
          so the ``Exception`` handler of the problem handler is wrapped by ``RequestContextErrorHandler``, which
          binds the tags again and adds ``X-Request-ID``.
        - The refusal catalogue is read beside the error catalogue when it is there, else from the folder of the
          ``erp_context`` library in the source tree.
    """

    SERVICE: ClassVar[str] = "platform"
    CONFIG_PATH: ClassVar[str] = "conf/app.yaml"
    LOGGER_PATH: ClassVar[str] = "conf/logger.yaml"
    ENV_PREFIX: ClassVar[str] = "erp"
    REFUSAL_CODES_FILE: ClassVar[str] = "refusal-codes.yaml"
    TAGS: ClassVar[List[Dict[str, str]]] = [{"name": "health", "description": "Whether the service is alive."}]

    def __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) -> None:
        """Keep the configuration.

        Args:
            config (PlatformConfig): The platform configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refusal_codes_path(self) -> Path:
        """Find the refusal catalogue file.

        Returns:
            Path: The file beside the error catalogue, else the one shipped with ``erp_context``.
        """
        beside = Path(self.config.error_codes_path).parent / self.REFUSAL_CODES_FILE
        if beside.is_file():
            self.logger.debug("Refusal catalogue found beside the error catalogue.")
            return beside
        self.logger.debug("Refusal catalogue taken from the erp_context library.")
        return Path(erp_context.__file__).resolve().parents[2] / "conf" / "catalogs" / self.REFUSAL_CODES_FILE

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(self) -> FastAPI:
        """Build the application.

        Returns:
            FastAPI: The application with ``/v1/health``, the problem+json handlers, the 405 handler of an
                unsupported operation and the company middleware.

        Raises:
            SEInvalidErrorCatalogException: If the error catalogue cannot be loaded.
        """
        app = FastAPI(openapi_tags=self.TAGS)
        app.state.logger = self.logger
        app.state.contract_service = ContractService(logger=self.logger)
        app.state.health_service = HealthService(self.logger)
        app.state.problem_service = ProblemService(Path(self.config.error_codes_path), logger=self.logger)
        app.include_router(health_router)
        problem_handler = ProblemHandler(app.state.problem_service, self.logger)
        problem_handler.register(app)
        context = CompanyContextService(RequestContextStore(), self.logger)
        try:
            errors = ErrorCatalog.load(Path(self.config.error_codes_path))
        except SEInvalidErrorCatalogException:
            self.logger.error("Cannot load the error catalogue.")
            raise
        app.add_exception_handler(
            SEOperationNotSupportedError,
            cast(ExceptionHandler, OperationNotSupportedHandler(errors, context, self.logger)),
        )
        catalog = RefusalCatalog.load(self._refusal_codes_path())
        context_config = ContextConfig(public_paths=self.config.public_paths)
        app.add_middleware(
            CompanyContextMiddleware,
            config=context_config,
            context=context,
            builder=ProblemBuilder(catalog, self.logger),
            logger=self.logger,
        )
        app.add_middleware(
            RequestContextMiddleware,
            company_header=context_config.company_header,
            logger=self.logger,
        )
        app.add_exception_handler(Exception, RequestContextErrorHandler(problem_handler.handle_unexpected))
        self.logger.info("Built the platform application with %d public paths.", len(self.config.public_paths))
        return app

    @classmethod
    def create(cls) -> FastAPI:
        """Build the application from the configuration of the working folder.

        Returns:
            FastAPI: The platform application.

        Raises:
            SEInvalidConfigSectionException: If a configuration section refuses a value.
            SEAppConfigError: If the configuration file cannot be read or validated.
        """
        LoggingSetup(Path(cls.LOGGER_PATH), cls.SERVICE).configure()
        logger: Logger = getLogger(__name__)
        overrides = EnvironmentOverrides(cls.ENV_PREFIX, os.environ, logger)
        config = AppConfigLoader(PlatformConfig, Path(cls.CONFIG_PATH), overrides, logger).read()
        logger.info("Building the %s application.", cls.SERVICE)
        return cls(config, logger).build()
