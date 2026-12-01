from __future__ import annotations

# Standard library imports
from logging import Logger

# Third-party imports
from fastapi import Request

# First-party imports
from erp_devops.service.health.health_service import HealthService
from erp_devops.service.request.request_service import RequestService
from erp_devops.service.ticket_draft.ticket_draft_service import TicketDraftService
from erp_devops.service.user_feature.user_feature_service import UserFeatureService
from erp_devops.service.user_ticket.user_ticket_service import UserTicketService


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


def get_request_service(request: Request) -> RequestService:
    """Return the service that files and reads the bug or feature requests.

    Args:
        request (Request): The request being answered.

    Returns:
        RequestService: The request service of the application.
    """
    service: RequestService = request.app.state.request_service
    return service


def get_user_ticket_service(request: Request) -> UserTicketService:
    """Return the service that reads the USER tickets.

    Args:
        request (Request): The request being answered.

    Returns:
        UserTicketService: The user ticket service of the application.
    """
    service: UserTicketService = request.app.state.user_ticket_service
    return service


def get_user_feature_service(request: Request) -> UserFeatureService:
    """Return the service that reads the USER features.

    Args:
        request (Request): The request being answered.

    Returns:
        UserFeatureService: The user feature service of the application.
    """
    service: UserFeatureService = request.app.state.user_feature_service
    return service


def get_ticket_draft_service(request: Request) -> TicketDraftService:
    """Return the service that builds the draft of the next ticket.

    Args:
        request (Request): The request being answered.

    Returns:
        TicketDraftService: The ticket draft service of the application.
    """
    service: TicketDraftService = request.app.state.ticket_draft_service
    return service
