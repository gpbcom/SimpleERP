from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, List

# Third-party imports
from fastapi import APIRouter, Body, Depends, HTTPException, Query, Response, status

# First-party imports
from erp_devops.api.dependencies import get_budget_service, get_devops_agent_service, get_logger, get_run_id
from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import SEDevOpsAgentRightForbiddenError
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.exceptions.budget_errors import SEBudgetError
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditDecision
from erp_models.schema.requests.agent.devops_agent.right_change import RightChange
from erp_models.schema.requests.github.read.read import ReadRequest

router = APIRouter(prefix="/v1")


@router.post("/agent-runs", tags=["agent-runs"], status_code=status.HTTP_201_CREATED)
async def record_run(
    payload: Annotated[DevOpsAgentRun, Body(description="The record of one agent run.")],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> DevOpsAgentRun:
    """Answer ``POST /v1/agent-runs``: record one run (BR-F25-11, E-F25-10).

    \f

    Args:
        payload (DevOpsAgentRun): The run, validated by FastAPI before the endpoint runs.
        service (DevOpsAgentService): Records the run and audits it.
        budgets (BudgetService): Evaluates the budget of the run's request once the run is stored.
        logger (Logger): Logger instance.

    Returns:
        DevOpsAgentRun: The run recorded, with 201.

    Raises:
        SEDevOpsAgentRunDuplicateError: If the run is already recorded, answered 409 by the problem handler.

    Notes:
        - FastAPI validates the body, and the registered problem handler answers a refusal with 422, naming the
          fields at fault.
        - **The budget is evaluated only after the record is stored**, so the maintainers are told at once (D398), and
          a refused record raises no notice. A failure of the evaluation never undoes the record.
    """
    logger.info("Start recording the agent run %s.", payload.run_id)
    recorded = await service.create(payload)
    try:
        await budgets.evaluate(recorded.request)
    except SEBudgetError:
        logger.warning("Could not evaluate the budget of the request of run %s.", recorded.run_id)
    logger.info("Recorded the run %s.", recorded.run_id)
    return recorded


@router.get("/agent-runs", tags=["agent-runs"])
async def list_runs(
    request: Annotated[int, Query(description="The request number.")],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[DevOpsAgentRun]:
    """Answer ``GET /v1/agent-runs?request=``: list the runs of one request.

    \f

    Args:
        request (int): The request number.
        service (DevOpsAgentService): Reads the runs.
        logger (Logger): Logger instance.

    Returns:
        List[DevOpsAgentRun]: The runs in recorded order, empty when there are none.
    """
    logger.info("Start listing the agent runs of the request %d.", request)
    runs = await service.list(request)
    logger.info("Answered the list of %d runs of a request.", len(runs))
    return runs


@router.post(
    "/agent-runs/reads",
    tags=["agent-runs"],
    responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}},
)
async def authorise_read(
    payload: Annotated[ReadRequest, Body(description="The read an agent asks to make.")],
    response: Response,
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> AuditEntry:
    """Answer ``POST /v1/agent-runs/reads``: decide and audit one read (BR-F25-04, BR-F25-11).

    \f

    Args:
        payload (ReadRequest): The read asked, validated by FastAPI before the endpoint runs.
        response (Response): The response, whose status is set to 403 when the read is refused.
        service (DevOpsAgentService): Decides the read and audits it.
        logger (Logger): Logger instance.

    Returns:
        AuditEntry: The audit entry, with 200 when allowed or 403 when refused.
    """
    logger.info("Start authorising a read of the run %s.", payload.run_id)
    entry = await service.authorise(payload)
    code = status.HTTP_403_FORBIDDEN if entry.decision is AuditDecision.REFUSED else status.HTTP_200_OK
    logger.debug("Decided the read with the status %d.", code)
    logger.info("Authorised and audited one read.")
    response.status_code = code
    return entry


@router.get("/agent-runs/{run_id}", tags=["agent-runs"])
async def get_run(
    run_id: Annotated[RecordId, Depends(get_run_id)],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> DevOpsAgentRun:
    """Answer ``GET /v1/agent-runs/{run_id}``: give one run.

    \f

    Args:
        run_id (RecordId): The run identifier.
        service (DevOpsAgentService): Reads the run.
        logger (Logger): Logger instance.

    Returns:
        DevOpsAgentRun: The run with 200.

    Raises:
        SEReadNotFoundError: If the run is unknown, answered 404 by the problem handler.
    """
    logger.info("Start reading the agent run %s.", run_id)
    run = await service.get(run_id)
    if run is None:
        logger.error("Answered 404 for an unknown run.")
        raise SEReadNotFoundError(f"Run not found: {run_id.value!r}.")
    logger.info("Answered the run %s.", run_id)
    return run


@router.post("/agent-rights", tags=["agent-rights"], response_model=DevOpsAgentRight)
async def change_right(
    body: Annotated[RightChange, Body()],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> DevOpsAgentRight:
    """Answer ``POST /v1/agent-rights``: grant or revoke one permission of the agents (UC-F25-17).

    \f

    Args:
        body (RightChange): The change asked, validated by FastAPI before the endpoint runs.
        service (DevOpsAgentService): Saves the change and audits it.
        logger (Logger): Logger instance.

    Returns:
        DevOpsAgentRight: The right saved.

    Raises:
        HTTPException: 403 for a grant that BR-F25-05 forbids.

    Notes:
        - No business rule is here: the service refuses and audits a forbidden grant (BR-F25-05).
    """
    logger.info("Start changing a right on %s.", body.repository)
    try:
        saved = await service.change_right(body)
    except SEDevOpsAgentRightForbiddenError as error:
        logger.error("Refused a forbidden grant on %s.", body.repository)
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail=type(error).__name__) from error
    logger.info("Saved a change of right on %s.", body.repository)
    return saved


@router.get("/agent-rights", tags=["agent-rights"], response_model=List[DevOpsAgentRight])
async def list_rights(
    repository: Annotated[str, Query()],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[DevOpsAgentRight]:
    """Answer ``GET /v1/agent-rights``: list the rights in force on one repository (UC-F25-17).

    \f

    Args:
        repository (str): The repository, as ``owner/name``.
        service (DevOpsAgentService): Reads the rights.
        logger (Logger): Logger instance.

    Returns:
        List[DevOpsAgentRight]: The last saved right of each permission.

    Raises:
        HTTPException: 422 when the repository is not written ``owner/name``.
    """
    logger.info("Start listing the rights of one repository.")
    if not RightChange.REPOSITORY_PATTERN.fullmatch(repository):
        logger.error("Refused an invalid rights request: %s.", ValueError.__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ValueError.__name__)
    rights = await service.rights(repository)
    logger.info("Answered %d rights of %s.", len(rights), repository)
    return rights
