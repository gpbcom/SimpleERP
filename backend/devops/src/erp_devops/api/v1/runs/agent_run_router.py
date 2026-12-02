from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict, List

# Third-party imports
from fastapi import APIRouter, Body, Depends, Query, status
from fastapi.responses import JSONResponse
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_devops.api.dependencies import get_agent_run_service, get_budget_service, get_logger
from erp_devops.api.v1.runs.run_problem_builder import RunProblemBuilder
from erp_devops.models.audit.enums import AuditDecision
from erp_devops.models.runs.agent_run import AgentRun
from erp_devops.models.runs.exceptions import (
    SEInvalidAgentReadException,
    SEInvalidAgentRunException,
    SEInvalidAgentWriteException,
    SEInvalidReadRequestException,
)
from erp_devops.models.runs.read_request import ReadRequest
from erp_devops.service.agent_run.agent_run_service import AgentRunService
from erp_devops.service.agent_run.exceptions import SEAgentRunDuplicateError
from erp_devops.service.budgets.budget_service import BudgetService
from erp_devops.service.budgets.exceptions import SEBudgetError

router = APIRouter(prefix="/v1/agent-runs", tags=["Agent runs"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def record_run(
    payload: Annotated[Dict[str, JsonValue], Body(description="The record of one agent run.")],
    service: Annotated[AgentRunService, Depends(get_agent_run_service)],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/agent-runs``: record one run (BR-F25-11, E-F25-10).

    \f

    Args:
        payload (Dict[str, JsonValue]): The run, validated here with ``AgentRun``.
        service (AgentRunService): Records the run and audits it.
        budgets (BudgetService): Evaluates the budget of the run's request once the run is stored.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The run with 201, or a problem with 409 or 422.

    Notes:
        - The body is validated inside the endpoint, so that a model exception is a 422 and never a 500.
        - **The budget is evaluated only after the record is stored**, so the maintainers are told at once (D398), and
          a refused record raises no notice. A failure of the evaluation never undoes the record.
    """
    problems = RunProblemBuilder()
    try:
        run = AgentRun.model_validate(payload)
    except (
        SEInvalidAgentRunException,
        SEInvalidAgentReadException,
        SEInvalidAgentWriteException,
        ValidationError,
    ) as error:
        fields = problems.fields_of(error)
        logger.warning("Refused an invalid agent run, fields %s.", fields)
        return problems.problem(status.HTTP_422_UNPROCESSABLE_CONTENT, "The agent run is invalid.", fields)
    try:
        recorded = await service.create(run)
    except SEAgentRunDuplicateError:
        logger.warning("Answered 409 for run %s.", run.run_id)
        return problems.problem(status.HTTP_409_CONFLICT, "The agent run is already recorded.", ["run_id"])
    try:
        await budgets.evaluate(recorded.request)
    except SEBudgetError:
        logger.warning("Could not evaluate the budget of the request of run %s.", recorded.run_id)
    return JSONResponse(status_code=status.HTTP_201_CREATED, content=recorded.model_dump(mode="json"))


@router.get("")
async def list_runs(
    request: Annotated[int, Query(description="The request number.")],
    service: Annotated[AgentRunService, Depends(get_agent_run_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[Dict[str, JsonValue]]:
    """Answer ``GET /v1/agent-runs?request=``: list the runs of one request.

    \f

    Args:
        request (int): The request number.
        service (AgentRunService): Reads the runs.
        logger (Logger): Logger instance.

    Returns:
        List[Dict[str, JsonValue]]: The runs in recorded order, empty when there are none.
    """
    runs = await service.list(request)
    logger.debug("Answered the list of %d runs of a request.", len(runs))
    return [run.model_dump(mode="json") for run in runs]


@router.post("/reads")
async def authorise_read(
    payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")],
    service: Annotated[AgentRunService, Depends(get_agent_run_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/agent-runs/reads``: decide and audit one read (BR-F25-04, BR-F25-11).

    \f

    Args:
        payload (Dict[str, JsonValue]): The read asked, validated here with ``ReadRequest``.
        service (AgentRunService): Decides the read and audits it.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The audit entry, with 200 when allowed, 403 when refused, or a problem with 422.
    """
    problems = RunProblemBuilder()
    try:
        read = ReadRequest.model_validate(payload)
    except (SEInvalidReadRequestException, ValidationError) as error:
        fields = problems.fields_of(error)
        logger.warning("Refused an invalid read request, fields %s.", fields)
        return problems.problem(status.HTTP_422_UNPROCESSABLE_CONTENT, "The read request is invalid.", fields)
    entry = await service.authorise(read)
    code = status.HTTP_403_FORBIDDEN if entry.decision is AuditDecision.REFUSED else status.HTTP_200_OK
    return JSONResponse(status_code=code, content=entry.model_dump(mode="json"))


@router.get("/{run_id}")
async def get_run(
    run_id: str,
    service: Annotated[AgentRunService, Depends(get_agent_run_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``GET /v1/agent-runs/{run_id}``: give one run.

    \f

    Args:
        run_id (str): The run identifier.
        service (AgentRunService): Reads the run.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The run with 200, or a problem with 404.
    """
    run = await service.get(run_id)
    if run is None:
        logger.warning("Answered 404 for an unknown run.")
        return RunProblemBuilder().problem(status.HTTP_404_NOT_FOUND, "The agent run was not found.", [])
    return JSONResponse(status_code=status.HTTP_200_OK, content=run.model_dump(mode="json"))
