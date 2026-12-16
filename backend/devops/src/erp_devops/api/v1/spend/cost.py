from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Depends, Path, Query

# First-party imports
from erp_devops.api.dependencies import get_cost_service, get_logger
from erp_devops.api.middlewares.role import RoleGuard
from erp_devops.service.spend.cost import CostService
from erp_models.schema.responses.spend.cost.page import RequestCostsPage
from erp_models.schema.responses.spend.cost.request import RequestCosts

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
) -> RequestCostsPage:
    """Answer ``GET /v1/costs/requests``: one page of requests with their costs.

    \f

    Args:
        costs (CostService): Reads the costs.
        logger (Logger): Logger instance.
        page (int): The page, from the first.
        size (int): How many requests a page holds at most.

    Returns:
        RequestCostsPage: The items, the page, the size and the total.
    """
    logger.info("Start answering page %d of costs.", page)
    result = await costs.list((page, size))
    logger.info("Answered a page of %d costs.", len(result.items))
    return result


@router.get("/requests/{request_id}", summary="Give the costs of one request.")
async def request_costs(
    request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_ID_MIN, description="The request number.")],
    costs: Annotated[CostService, Depends(get_cost_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RequestCosts:
    """Answer ``GET /v1/costs/requests/{request_id}``: the costs of one request.

    \f

    Args:
        request_id (int): The request number.
        costs (CostService): Reads the costs.
        logger (Logger): Logger instance.

    Returns:
        RequestCosts: The total, the cost per kind and the cost of each run.
    """
    logger.info("Start answering the costs of request %d.", request_id)
    found = await costs.request_costs(request_id)
    logger.info("Answered the costs of request %d.", request_id)
    return found
