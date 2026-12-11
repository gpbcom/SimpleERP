from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Annotated, List, Optional

# Third-party imports
from fastapi import Depends, HTTPException, Path, Query, Request, status
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.quality import QualityService
from erp_devops.service.copy.copy import CopyService
from erp_devops.service.exceptions import SEReadNotFoundError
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
from erp_models.base.exceptions import SETextGuardNulCharacter
from erp_models.base.text_guard import TextGuard
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.platform.audit.exceptions import SEInvalidAuditQueryException
from erp_models.schema.requests.platform.audit.query import AuditQuery
from erp_models.schema.requests.request.vote.exceptions import SERequestVoteQueryInvalidVoter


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


def refuse_nul_text(request: Request) -> None:
    """Refuse a request whose path, query or company header holds the NUL character.

    Args:
        request (Request): The request being answered.

    Raises:
        SETextGuardNulCharacter: When a text of the path, the query or the company header holds the NUL character.

    Notes:
        - **The text is never logged.**
        - It is an application-wide dependency, so that PostgreSQL never receives a text it cannot store.
    """
    logger = get_logger(request)
    texts: List[JsonValue] = [str(request.url.path), request.url.query, request.headers.get("X-SimpleERP-Company", "")]
    texts.extend(str(value) for value in request.path_params.values())
    texts.extend(request.query_params.keys())
    texts.extend(request.query_params.values())
    try:
        TextGuard.refuse_nul(texts)
    except SETextGuardNulCharacter:
        logger.error("Refused a request with the NUL character.")
        raise
    logger.debug("Checked the texts of the request.")


def get_company(request: Request) -> CompanyId:
    """Return the company of the caller, from the ``X-SimpleERP-Company`` header.

    Args:
        request (Request): The request being answered.

    Returns:
        CompanyId: The company, stripped.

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
    return CompanyId(value=company)


def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId:
    """Return the identifier of the run of the path.

    Args:
        run_id (str): The raw text of the path.
        logger (Logger): Logger instance.

    Returns:
        RecordId: The identifier, stripped.

    Raises:
        SEReadNotFoundError: When the text is blank.

    Notes:
        - **The text is never logged.**
        - FastAPI refuses a model as a path scalar, so the text is read here and the endpoint gets the typed id.
    """
    if not run_id.strip():
        logger.error("Refused a blank run identifier.")
        raise SEReadNotFoundError("Run not found.")
    logger.debug("Resolved the run identifier of the path.")
    return RecordId(value=run_id)


def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId:
    """Return the reference of the path.

    Args:
        reference (str): The raw text of the path.
        logger (Logger): Logger instance.

    Returns:
        RecordId: The reference, stripped.

    Raises:
        SEReadNotFoundError: When the text is blank.

    Notes:
        - **The text is never logged.**
    """
    if not reference.strip():
        logger.error("Refused a blank reference.")
        raise SEReadNotFoundError("Request not found.")
    logger.debug("Resolved the reference of the path.")
    return RecordId(value=reference)


def get_voter(
    logger: Annotated[Logger, Depends(get_logger)],
    voter: Annotated[Optional[str], Query(alias="company", description="The voting company to keep.")] = None,
) -> Optional[CompanyId]:
    """Return the voting company of the query.

    Args:
        logger (Logger): Logger instance.
        voter (Optional[str]): The raw text of the ``company`` query parameter.

    Returns:
        Optional[CompanyId]: The company, stripped, or ``None`` when the parameter is missing.

    Raises:
        SERequestVoteQueryInvalidVoter: When the text is blank.

    Notes:
        - **The text is never logged.**
    """
    if voter is None:
        logger.debug("Resolved no voting company.")
        return None
    if not voter.strip():
        logger.error("Refused a blank voting company.")
        raise SERequestVoteQueryInvalidVoter("Invalid voter: a blank text. Must be a non-empty text.")
    logger.debug("Resolved the voting company of the query.")
    return CompanyId(value=voter)


def get_audit_query(
    logger: Annotated[Logger, Depends(get_logger)],
    kind: Optional[str] = None,
    request: Optional[int] = None,
    run_id: Optional[str] = None,
    since: Optional[str] = None,
    until: Optional[str] = None,
    offset: int = 0,
    limit: int = 50,
) -> AuditQuery:
    """Return the audit query of the query parameters.

    Args:
        logger (Logger): Logger instance.
        kind (Optional[str]): Keep only the entries of this kind.
        request (Optional[int]): Keep only the entries of this request.
        run_id (Optional[str]): Keep only the entries of this agent run.
        since (Optional[str]): Keep only the entries from this ISO 8601 date on.
        until (Optional[str]): Keep only the entries up to this ISO 8601 date.
        offset (int): How many entries to skip.
        limit (int): How many entries a page holds.

    Returns:
        AuditQuery: The validated query.

    Raises:
        HTTPException: With status 422, when ``AuditQuery`` refuses the query.
    """
    try:
        query = AuditQuery.model_validate(
            {
                "kind": kind,
                "request": request,
                "run_id": run_id,
                "since": since,
                "until": until,
                "offset": offset,
                "limit": limit,
            }
        )
    except (SEInvalidAuditQueryException, ValidationError) as error:
        logger.error("Refused an invalid audit query: %s.", type(error).__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(error)) from error
    logger.debug("Resolved the audit query.")
    return query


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
