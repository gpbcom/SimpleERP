from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict, List

# Third-party imports
from fastapi import APIRouter, Body, Depends, Query, status
from fastapi.responses import JSONResponse
from pydantic import JsonValue

# First-party imports
from erp_devops.api.dependencies import get_agent_run_service, get_budget_service, get_logger
from erp_devops.models.audit.enums import AuditDecision
from erp_devops.models.devops_agent_runs.devops_agent_run import DevopsAgentRun
from erp_devops.models.reads.read import ReadRequest
from erp_devops.service.budget.budget import BudgetService
from erp_devops.service.budget.exceptions.budget_errors import SEBudgetError
from erp_devops.service.devops_agent_run.devops_agent_run import DevopsAgentRunService
from erp_devops.service.read.exceptions.read_errors import SEReadNotFoundError

router = APIRouter(prefix="/v1/agent-runs", tags=["Agent runs"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def record_run(
    payload: Annotated[Dict[str, JsonValue], Body(description="The record of one agent run.")],
    service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/agent-runs``: record one run (BR-F25-11, E-F25-10).

    \f

    Args:
        payload (Dict[str, JsonValue]): The run, validated here with ``DevopsAgentRun``.
        service (DevopsAgentRunService): Records the run and audits it.
        budgets (BudgetService): Evaluates the budget of the run's request once the run is stored.
        logger (Logger): Logger instance.

    Returns:
        JSONResponse: The run with 201.

    Raises:
        SEInvalidDevopsAgentRunException: If the run is invalid, answered 422 by the problem handler.
        SEDevopsAgentRunDuplicateError: If the run is already recorded, answered 409 by the problem handler.

    Notes:
        - The body is validated inside the endpoint, so that a model exception is a 422 and never a 500: the
          registered problem handler answers it, naming the fields at fault.
        - **The budget is evaluated only after the record is stored**, so the maintainers are told at once (D398), and
          a refused record raises no notice. A failure of the evaluation never undoes the record.
    """
    run = DevopsAgentRun.model_validate(payload)
    recorded = await service.create(run)
    try:
        await budgets.evaluate(recorded.request)
    except SEBudgetError:
        logger.warning("Could not evaluate the budget of the request of run %s.", recorded.run_id)
    logger.info("Recorded the run %s.", recorded.run_id)
    return JSONResponse(status_code=status.HTTP_201_CREATED, content=recorded.model_dump(mode="json"))


@router.get("")
async def list_runs(
    request: Annotated[int, Query(description="The request number.")],
    service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> List[Dict[str, JsonValue]]:
    """Answer ``GET /v1/agent-runs?request=``: list the runs of one request.

    \f

    Args:
        request (int): The request number.
        service (DevopsAgentRunService): Reads the runs.
        logger (Logger): Logger instance.

    Returns:
        List[Dict[str, JsonValue]]: The runs in recorded order, empty when there are none.
    """
    runs = await service.list(request)
    logger.info("Answered the list of %d runs of a request.", len(runs))
    return [run.model_dump(mode="json") for run in runs]


@router.post("/reads")
async def authorise_read(
    payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")],
    service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``POST /v1/agent-runs/reads``: decide and audit one read (BR-F25-04, BR-F25-11).

    \f

    Args:
        payload (Dict[str, JsonValue]): The read asked, validated here with ``ReadRequest``.
        service (DevopsAgentRunService): Decides the read and audits it.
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


@router.get("/{run_id}")
async def get_run(
    run_id: str,
    service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> JSONResponse:
    """Answer ``GET /v1/agent-runs/{run_id}``: give one run.

    \f

    Args:
        run_id (str): The run identifier.
        service (DevopsAgentRunService): Reads the run.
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
