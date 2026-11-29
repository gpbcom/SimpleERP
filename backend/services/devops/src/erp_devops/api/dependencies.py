from __future__ import annotations

# Standard library imports
from logging import Logger

# Third-party imports
from fastapi import Request

# First-party imports
from erp_devops.service.health.health_service import HealthService
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.service.reads.issue_reader import IssueReader
from erp_devops.service.reads.request_reader import RequestReader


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
    """Return the service that answers the health.

    Args:
        request (Request): The request being answered.

    Returns:
        HealthService: The health service of the application.
    """
    service: HealthService = request.app.state.health_service
    return service


def get_intake_service(request: Request) -> IntakeService:
    """Return the service that files the bug or feature requests.

    Args:
        request (Request): The request being answered.

    Returns:
        IntakeService: The intake service of the application.
    """
    service: IntakeService = request.app.state.intake_service
    return service


def get_request_reader(request: Request) -> RequestReader:
    """Return the reader of the stored bug or feature requests.

    Args:
        request (Request): The request being answered.

    Returns:
        RequestReader: The request reader of the application.
    """
    reader: RequestReader = request.app.state.request_reader
    return reader


def get_issue_reader(request: Request) -> IssueReader:
    """Return the reader of the USER features and tickets on GitHub.

    Args:
        request (Request): The request being answered.

    Returns:
        IssueReader: The issue reader of the application.
    """
    reader: IssueReader = request.app.state.issue_reader
    return reader
