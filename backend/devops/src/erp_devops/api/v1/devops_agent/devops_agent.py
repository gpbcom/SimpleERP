from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict, List

# Third-party imports
from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from fastapi.responses import JSONResponse
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.api.dependencies import get_budget_service, get_devops_agent_service, get_logger
from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import SEDevOpsAgentRightForbiddenError
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.exceptions.budget_errors import SEBudgetError
from erp_models.records.agent.devops_agent_right.devops_agent_right import DevOpsAgentRight
from erp_models.records.agent.devops_agent_run.devops_agent_run import DevOpsAgentRun
from erp_models.records.platform.audit_entry.enums import AuditDecision
from erp_models.schema.requests.agent.right_change.exceptions import SEInvalidRightChangeException
from erp_models.schema.requests.agent.right_change.right_change import RightChange
from erp_models.schema.requests.github.read.read import ReadRequest

router = APIRouter(prefix="/v1")


@router.post("/agent-runs", tags=["Agent runs"], status_code=status.HTTP_201_CREATED)
async def record_run(
    payload: Annotated[Dict[str, JsonValue], Body(description="The record of one agent run.")],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/agent-runs``: record one run (BR-F25-11, E-F25-10).

    \f

    Args:
        payload (Dict[str, JsonValue]): The run, validated here with ``DevOpsAgentRun``.
        service (DevOpsAgentService): Records the run and audits it.
        budgets (BudgetService): Evaluates the budget of the run's request once the run is stored.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The run with 201.

    Raises:
        SEInvalidDevOpsAgentRunException: If the run is invalid, answered 422 by the problem handler.
        SEDevOpsAgentRunDuplicateError: If the run is already recorded, answered 409 by the problem handler.

    Notes:
        - The body is validated inside the endpoint, so that a model exception is a 422 and never a 500: the
          registered problem handler answers it, naming the fields at fault.
        - **The budget is evaluated only after the record is stored**, so the maintainers are told at once (D398), and
          a refused record raises no notice. A failure of the evaluation never undoes the record.
    """
    run = DevOpsAgentRun.model_validate(payload)
    recorded = await service.create(run)
    try:
        await budgets.evaluate(recorded.request)
    except SEBudgetError:
        logger.warning("Could not evaluate the budget of the request of run %s.", recorded.run_id)
    logger.info("Recorded the run %s.", recorded.run_id)
    return JSONResponse(status_code=status.HTTP_201_CREATED, content=recorded.model_dump(mode="json"))


@router.get("/agent-runs", tags=["Agent runs"])
async def list_runs(
    request: Annotated[int, Query(description="The request number.")],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[Dict[str, JsonValue]]:
    """Answer ``GET /v1/agent-runs?request=``: list the runs of one request.

    \f

    Args:
        request (int): The request number.
        service (DevOpsAgentService): Reads the runs.
        logger (Logger): Logger instance.

    Returns:
        List[Dict[str, JsonValue]]: The runs in recorded order, empty when there are none.
    """
    runs = await service.list(request)
    logger.info("Answered the list of %d runs of a request.", len(runs))
    return [run.model_dump(mode="json") for run in runs]


@router.post("/agent-runs/reads", tags=["Agent runs"])
async def authorise_read(
    payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/agent-runs/reads``: decide and audit one read (BR-F25-04, BR-F25-11).

    \f

    Args:
        payload (Dict[str, JsonValue]): The read asked, validated here with ``ReadRequest``.
        service (DevOpsAgentService): Decides the read and audits it.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The audit entry, with 200 when allowed or 403 when refused.

    Raises:
        SEInvalidReadRequestException: If the read is invalid, answered 422 by the problem handler.
    """
    read = ReadRequest.model_validate(payload)
    entry = await service.authorise(read)
    code = status.HTTP_403_FORBIDDEN if entry.decision is AuditDecision.REFUSED else status.HTTP_200_OK
    logger.debug("Decided the read with the status %d.", code)
    logger.info("Authorised and audited one read.")
    return JSONResponse(status_code=code, content=entry.model_dump(mode="json"))


@router.get("/agent-runs/{run_id}", tags=["Agent runs"])
async def get_run(
    run_id: str,
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``GET /v1/agent-runs/{run_id}``: give one run.

    \f

    Args:
        run_id (str): The run identifier.
        service (DevOpsAgentService): Reads the run.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The run with 200.

    Raises:
        SEReadNotFoundError: If the run is unknown, answered 404 by the problem handler.
    """
    run = await service.get(run_id)
    if run is None:
        logger.error("Answered 404 for an unknown run.")
        raise SEReadNotFoundError(f"Run not found: {run_id!r}.")
    logger.info("Answered the run %s.", run_id)
    return JSONResponse(status_code=status.HTTP_200_OK, content=run.model_dump(mode="json"))


@router.post("/agent-rights", tags=["agent-rights"], response_model=DevOpsAgentRight)
async def change_right(
    body: Annotated[Dict[str, JsonValue], Body()],
    service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> DevOpsAgentRight:
    """Answer ``POST /v1/agent-rights``: grant or revoke one permission of the agents (UC-F25-17).

    \f

    Args:
        body (Dict[str, JsonValue]): The change asked.
        service (DevOpsAgentService): Saves the change and audits it.
        logger (Logger): Logger instance.

    Returns:
        DevOpsAgentRight: The right saved.

    Raises:
        HTTPException: 422 for an invalid body, 403 for a grant that BR-F25-05 forbids.

    Notes:
        - No business rule is here: the service refuses and audits a forbidden grant (BR-F25-05).
        - The body is validated in the endpoint, so that the SE exceptions of the model, which Pydantic lets through,
          are answered with 422 like a ``ValidationError``.
    """
    try:
        change = RightChange.model_validate(body)
    except (ValidationError, SEInvalidRightChangeException) as error:
        logger.error("Refused an invalid rights request: %s.", type(error).__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=type(error).__name__) from error
    try:
        saved = await service.change_right(change)
    except SEDevOpsAgentRightForbiddenError as error:
        logger.error("Refused a forbidden grant on %s.", change.repository)
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail=type(error).__name__) from error
    logger.info("Saved a change of right on %s.", change.repository)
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
    if not RightChange.REPOSITORY_PATTERN.fullmatch(repository):
        logger.error("Refused an invalid rights request: %s.", ValueError.__name__)
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=ValueError.__name__)
    rights = await service.rights(repository)
    logger.info("Answered %d rights of %s.", len(rights), repository)
    return rights
