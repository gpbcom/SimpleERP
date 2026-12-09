from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# Third-party imports
from fastapi import HTTPException, Request, status

# First-party imports
from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.quality import QualityService
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.github.user.feature import UserFeatureService
from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.service.github.vulnerability_case import VulnerabilityCaseService
from erp_devops.service.platform.audit import AuditService
from erp_devops.service.platform.health import HealthService
from erp_devops.service.request.request import RequestService
from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService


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


def get_company(request: Request) -> str:
    """Return the company of the caller, from the ``X-SimpleERP-Company`` header.

    Args:
        request (Request): The request being answered.

    Returns:
        str: The company, stripped.

    Raises:
        HTTPException: 403 when the header is missing or blank.

    Notes:
        - **The company is never logged.**
    """
    logger = get_logger(request)
    company = request.headers.get("X-SimpleERP-Company", "").strip()
    if not company:
        logger.error("Refused a caller with no company.")
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="SECompanyMissing")
    logger.debug("Resolved the company of the caller.")
    return company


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


def get_devops_agent_service(request: Request) -> DevOpsAgentService:
    """Return the service that records the agent runs, decides their reads and changes the rights of the agents.

    Args:
        request (Request): The request being answered.

    Returns:
        DevOpsAgentService: The agent service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "devops_agent_service")
    service: DevOpsAgentService = request.app.state.devops_agent_service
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


def get_request_status_service(request: Request) -> RequestStatusService:
    """Return the service that follows the status of the requests, their comments and their ratings.

    Args:
        request (Request): The request being answered.

    Returns:
        RequestStatusService: The request status service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "request_status_service")
    service: RequestStatusService = request.app.state.request_status_service
    return service


def get_request_vote_service(request: Request) -> RequestVoteService:
    """Return the service that lists the declined requests and counts, withdraws and lists the votes.

    Args:
        request (Request): The request being answered.

    Returns:
        RequestVoteService: The request vote service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "request_vote_service")
    service: RequestVoteService = request.app.state.request_vote_service
    return service


def get_copy_service(request: Request) -> CopyService:
    """Return the service that masks, copies and reads the copies.

    Args:
        request (Request): The request being answered.

    Returns:
        CopyService: The copy service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "copy_service")
    service: CopyService = request.app.state.copy_service
    return service


def get_cost_service(request: Request) -> CostService:
    """Return the service that records and reads the costs.

    Args:
        request (Request): The request being answered.

    Returns:
        CostService: The cost service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "cost_service")
    service: CostService = request.app.state.cost_service
    return service


def get_quality_service(request: Request) -> QualityService:
    """Return the service that measures the quality of the agents.

    Args:
        request (Request): The request being answered.

    Returns:
        QualityService: The quality service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "quality_service")
    service: QualityService = request.app.state.quality_service
    return service


def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService:
    """Return the service that handles the vulnerability cases.

    Args:
        request (Request): The request being answered.

    Returns:
        VulnerabilityCaseService: The vulnerability case service of the application.
    """
    logger = get_logger(request)
    logger.debug("Resolved the %s of the application.", "vulnerability_case_service")
    service: VulnerabilityCaseService = request.app.state.vulnerability_case_service
    return service
