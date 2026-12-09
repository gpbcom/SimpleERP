from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated, Dict

# Third-party imports
from fastapi import APIRouter, Depends, Path, Query
from pydantic import JsonValue

# First-party imports
from erp_devops.api.dependencies import get_cost_service, get_logger
from erp_devops.api.role_guard import RoleGuard
from erp_devops.service.spend.cost import CostService
from erp_models.schema.responses.spend.request_costs.request_costs import RequestCosts
from erp_models.schema.responses.spend.request_costs_page.request_costs_page import RequestCostsPage

router = APIRouter(
    prefix="/v1/costs",
    tags=["costs"],
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))],
)


@router.get("/requests", summary="Page the costs of the requests.")
async def page(
    costs: Annotated[CostService, Depends(get_cost_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description="The page, from the first.")] = 1,
    size: Annotated[
        int,
        Query(
            ge=RequestCostsPage.SIZE_MIN,
            le=RequestCostsPage.SIZE_MAX,
            description="How many requests a page holds.",
        ),
    ] = 50,
) -> Dict[str, JsonValue]:
    """Answer ``GET /v1/costs/requests``: one page of requests with their costs.

    \f

    Args:
        costs (CostService): Reads the costs.
        logger (Logger): Logger instance.
        page (int): The page, from the first.
        size (int): How many requests a page holds at most.

    Returns:
        Dict[str, JsonValue]: The items, the page, the size and the total.
    """
    result = await costs.list((page, size))
    logger.info("Answered a page of %d costs.", len(result.items))
    return {
        "items": [
            {
                "request_id": item.request,
                "total_eur": str(item.total_eur),
                "kinds": [
                    {"kind": line.work_kind, "cost_eur": str(line.cost_eur), "run_count": line.runs}
                    for line in item.kinds
                ],
                "runs": [
                    {
                        "run_id": run.run_id,
                        "request_id": run.request,
                        "kind": run.work_kind,
                        "cost_eur": str(run.cost_eur),
                        "turns": run.turns,
                    }
                    for run in item.runs
                ],
            }
            for item in result.items
        ],
        "page": result.page,
        "size": result.size,
        "total": result.total,
    }


@router.get("/requests/{request_id}", summary="Give the costs of one request.")
async def request_costs(
    request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description="The request number.")],
    costs: Annotated[CostService, Depends(get_cost_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> Dict[str, JsonValue]:
    """Answer ``GET /v1/costs/requests/{request_id}``: the costs of one request.

    \f

    Args:
        request_id (int): The request number.
        costs (CostService): Reads the costs.
        logger (Logger): Logger instance.

    Returns:
        Dict[str, JsonValue]: The total, the cost per kind and the cost of each run.
    """
    found = await costs.request_costs(request_id)
    logger.info("Answered the costs of request %d.", request_id)
    return {
        "request_id": found.request,
        "total_eur": str(found.total_eur),
        "kinds": [
            {"kind": line.work_kind, "cost_eur": str(line.cost_eur), "run_count": line.runs} for line in found.kinds
        ],
        "runs": [
            {
                "run_id": run.run_id,
                "request_id": run.request,
                "kind": run.work_kind,
                "cost_eur": str(run.cost_eur),
                "turns": run.turns,
            }
            for run in found.runs
        ],
    }
