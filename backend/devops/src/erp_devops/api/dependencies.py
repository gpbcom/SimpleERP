from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# Third-party imports
from fastapi import Request

# First-party imports
from erp_devops.service.audit.audit import AuditService
from erp_devops.service.budget.budget import BudgetService
from erp_devops.service.devops_agent_rights.devops_agent_rights import DevopsAgentRightsService
from erp_devops.service.devops_agent_run.devops_agent_run import DevopsAgentRunService
from erp_devops.service.health.health import HealthService
from erp_devops.service.request.request import RequestService
from erp_devops.service.ticket_draft.ticket_draft import TicketDraftService
from erp_devops.service.user_feature.user_feature import UserFeatureService
from erp_devops.service.user_ticket.user_ticket import UserTicketService


def get_logger(request: Request) -> Logger:
    """Return the logger of the service.

    Args:
        request (Request): The request being answered.

    Returns:
        Logger: The logger the application factory was given, or the one of this module when it gave none.
    """
    state_logger: Optional[Logger] = getattr(request.app.state, "logger", None)
    logger = state_logger if state_logger else getLogger(__name__)
    logger.debug("Resolved the logger of the application.")
    return logger


def get_health_service(request: Request) -> HealthService:
    """Return the service that answers the health.

    Args:
        request (Request): The request being answered.

    Returns:
        HealthService: The health service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "health_service")
    service: HealthService = request.app.state.health_service
    return service


def get_request_service(request: Request) -> RequestService:
    """Return the service that files and reads the bug or feature requests.

    Args:
        request (Request): The request being answered.

    Returns:
        RequestService: The request service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "request_service")
    service: RequestService = request.app.state.request_service
    return service


def get_user_ticket_service(request: Request) -> UserTicketService:
    """Return the service that reads the USER tickets.

    Args:
        request (Request): The request being answered.

    Returns:
        UserTicketService: The user ticket service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "user_ticket_service")
    service: UserTicketService = request.app.state.user_ticket_service
    return service


def get_user_feature_service(request: Request) -> UserFeatureService:
    """Return the service that reads the USER features.

    Args:
        request (Request): The request being answered.

    Returns:
        UserFeatureService: The user feature service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "user_feature_service")
    service: UserFeatureService = request.app.state.user_feature_service
    return service


def get_ticket_draft_service(request: Request) -> TicketDraftService:
    """Return the service that builds the draft of the next ticket.

    Args:
        request (Request): The request being answered.

    Returns:
        TicketDraftService: The ticket draft service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "ticket_draft_service")
    service: TicketDraftService = request.app.state.ticket_draft_service
    return service


def get_agent_run_service(request: Request) -> DevopsAgentRunService:
    """Return the service that records the agent runs and decides their reads.

    Args:
        request (Request): The request being answered.

    Returns:
        DevopsAgentRunService: The agent run service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "agent_run_service")
    service: DevopsAgentRunService = request.app.state.agent_run_service
    return service


def get_agent_rights_service(request: Request) -> DevopsAgentRightsService:
    """Return the service that changes and reads the rights of the agents.

    Args:
        request (Request): The request being answered.

    Returns:
        DevopsAgentRightsService: The agent rights service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "agent_rights_service")
    service: DevopsAgentRightsService = request.app.state.agent_rights_service
    return service


def get_audit_service(request: Request) -> AuditService:
    """Return the service that records and pages the audit trail of the agents.

    Args:
        request (Request): The request being answered.

    Returns:
        AuditService: The audit service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "audit_service")
    service: AuditService = request.app.state.audit_service
    return service


def get_budget_service(request: Request) -> BudgetService:
    """Return the service that sets the budgets, follows them and warns the maintainers.

    Args:
        request (Request): The request being answered.

    Returns:
        BudgetService: The budget service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "budget_service")
    service: BudgetService = request.app.state.budget_service
    return service
