from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Annotated

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, Request

# First-party imports
from erp_devops.api.dependencies import get_budget_service, get_logger
from erp_devops.api.role_guard import RoleGuard
from erp_devops.service.spend.budget import BudgetService
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.records.spend.budget.request import RequestBudget
from erp_models.schema.requests.spend.budget.setting import BudgetSetting
from erp_models.schema.responses.spend.budget.notice_page import BudgetNoticePage
from erp_models.schema.responses.spend.budget.run_admission import RunAdmission
from erp_models.schema.responses.spend.budget.status import BudgetStatus
from erp_models.schema.responses.spend.budget.version import BudgetVersion

router = APIRouter(prefix="/v1", tags=["budgets"])


@router.put(
    "/requests/{request_id}/budget",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))],
    summary="Set the budget of a request.",
)
async def set_budget(
    request: Request,
    request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
    payload: Annotated[BudgetSetting, Body(description="The budget: its amount in euros.")],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> BudgetVersion:
    """Answer ``PUT /v1/requests/{request_id}/budget``: set the budget of a request.

    \f

    Args:
        request (Request): The request being answered, which names the caller's role.
        request_id (int): The request number.
        payload (BudgetSetting): The body, validated by FastAPI before the endpoint runs.
        budgets (BudgetService): Sets the budget.
        logger (Logger): Logger instance.

    Returns:
        BudgetVersion: The version of the budget kept.
    """
    logger.info("Start setting the budget of request %d.", request_id)
    role = ActorRole(request.headers[RoleGuard.HEADER])
    saved = await budgets.set_budget(request_id, payload.amount_eur, role)
    logger.info("Set the budget of request %d as the role %s.", request_id, role.value)
    return BudgetVersion.from_budget(saved)


@router.get(
    "/requests/{request_id}/budget",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))],
    summary="Give where a request stands against its budget.",
)
async def budget(
    request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> BudgetStatus:
    """Answer ``GET /v1/requests/{request_id}/budget``: where a request stands against its budget.

    \f

    Args:
        request_id (int): The request number.
        budgets (BudgetService): Reads the budget.
        logger (Logger): Logger instance.

    Returns:
        BudgetStatus: The budget, the spend, the share and the state.
    """
    logger.info("Start answering the budget of request %d.", request_id)
    logger.info("Answered the budget of request %d.", request_id)
    return await budgets.status(request_id)


@router.get(
    "/requests/{request_id}/run-admission",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))],
    summary="Decide whether the next run of a request may start.",
)
async def run_admission(
    request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
    kind: Annotated[
        str, Query(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]*$", description="The kind of work the run would do.")
    ],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> RunAdmission:
    """Answer ``GET /v1/requests/{request_id}/run-admission``: may the next run start?

    \f

    Args:
        request_id (int): The request number.
        kind (str): The kind of work the run would do.
        budgets (BudgetService): Decides the admission.
        logger (Logger): Logger instance.

    Returns:
        RunAdmission: The decision, the turn limit of the kind and the status.
    """
    logger.info("Start answering the run admission of request %d.", request_id)
    admission = await budgets.admit(request_id, kind)
    logger.info("Answered the run admission of request %d.", request_id)
    return admission


@router.get(
    "/budget-notices",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))],
    summary="Page the notices to the maintainers, newest first.",
)
async def notices(
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
    page: Annotated[int, Query(ge=1, description="The page, from the first.")] = 1,
    size: Annotated[int, Query(ge=1, le=200, description="How many notices a page holds.")] = 50,
) -> BudgetNoticePage:
    """Answer ``GET /v1/budget-notices``: one page of notices, newest first.

    \f

    Args:
        budgets (BudgetService): Lists the notices.
        logger (Logger): Logger instance.
        page (int): The page, from the first.
        size (int): How many notices a page holds at most.

    Returns:
        BudgetNoticePage: The items, the page, the size and the total.
    """
    logger.info("Start answering a page of notices.")
    every = await budgets.budget_repository.list_notices((0, BudgetService.NOTICES_LIMIT))
    start = (page - 1) * size
    items = every[start : start + size]
    logger.info("Answered a page of %d notices.", len(items))
    return BudgetNoticePage(items=items, page=page, size=size, total=len(every))
