from __future__ import annotations

# Standard library imports
from logging import Logger

# Third-party imports
from fastapi import Request

# First-party imports
from erp_platform.service.health.health_service import HealthService


def get_logger(request: Request) -> Logger:
    """Return the logger of the service.

    Args:
        request (Request): The request being answered.

    Returns:
        Logger: The logger the application factory was given.
    """
    logger: Logger = request.app.state.logger
    return logger


def get_health_service(request: Request) -> HealthService:
    """Return the service that answers the health check.

    Args:
        request (Request): The request being answered.

    Returns:
        HealthService: The health service of the application.
    """
    service: HealthService = request.app.state.health_service
    return service
