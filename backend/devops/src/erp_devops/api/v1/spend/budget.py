from __future__ import annotations

# Standard library imports
from decimal import Decimal, InvalidOperation
from logging import Logger
from typing import Annotated, Dict, List

# Third-party imports
from fastapi import APIRouter, Body, Depends, Path, Query, Request
from pydantic import JsonValue

# First-party imports
from erp_devops.api.dependencies import get_budget_service, get_logger
from erp_devops.api.role_guard import RoleGuard
from erp_devops.service.spend.budget import BudgetService
from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.records.spend.request_budget.exceptions import SERequestBudgetInvalidAmountEur
from erp_models.records.spend.request_budget.request_budget import RequestBudget

router = APIRouter(prefix="/v1", tags=["budgets"])


@router.put(
    "/requests/{request_id}/budget",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER)))],
    summary="Set the budget of a request.",
)
async def set_budget(
    request: Request,
    request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
    payload: Annotated[Dict[str, JsonValue], Body(description="The budget: its amount in euros.")],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> Dict[str, JsonValue]:
    """Answer ``PUT /v1/requests/{request_id}/budget``: set the budget of a request.

    \f

    Args:
        request (Request): The request being answered, which names the caller's role.
        request_id (int): The request number.
        payload (Dict[str, JsonValue]): The body, ``{"amount_eur": ...}``.
        budgets (BudgetService): Sets the budget.
        logger (Logger): Logger instance.

    Returns:
        Dict[str, JsonValue]: The version of the budget kept.

    Raises:
        SERequestBudgetInvalidAmountEur: If the amount is not a valid budget, answered 422.
    """
    role = ActorRole(request.headers[RoleGuard.HEADER])
    raw = payload.get("amount_eur")
    if sorted(payload) != ["amount_eur"] or isinstance(raw, bool) or not isinstance(raw, (str, int)):
        logger.error("Refused a budget body that is not an amount.")
        raise SERequestBudgetInvalidAmountEur(
            f"Invalid amount_eur: {raw!r}. "  # noqa: E501
            "Must be the only key of the body, a number of euros."
        )
    try:
        amount = Decimal(str(raw).strip())
    except InvalidOperation as error:
        logger.error("Refused a budget that is not a number.")
        raise SERequestBudgetInvalidAmountEur(
            f"Invalid amount_eur: {raw!r}. "  # noqa: E501
            "Must be a number of euros."
        ) from error
    saved = await budgets.set_budget(request_id, amount, role)
    body = saved.model_dump(mode="json")
    body["request_id"] = body.pop("request")
    logger.info("Set the budget of request %d as the role %s.", request_id, role.value)
    return body


@router.get(
    "/requests/{request_id}/budget",
    dependencies=[Depends(RoleGuard((RoleGuard.MAINTAINER, RoleGuard.HOSTING_ENGINEER, RoleGuard.OWNER)))],
    summary="Give where a request stands against its budget.",
)
async def budget(
    request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description="The request number.")],
    budgets: Annotated[BudgetService, Depends(get_budget_service)],
    logger: Annotated[Logger, Depends(get_logger)],
) -> Dict[str, JsonValue]:
    """Answer ``GET /v1/requests/{request_id}/budget``: where a request stands against its budget.

    \f

    Args:
        request_id (int): The request number.
        budgets (BudgetService): Reads the budget.
        logger (Logger): Logger instance.

    Returns:
        Dict[str, JsonValue]: The budget, the spend, the share and the state.
    """
    body = (await budgets.status(request_id)).model_dump(mode="json")
    body["request_id"] = body.pop("request")
    logger.info("Answered the budget of request %d.", request_id)
    return body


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
) -> Dict[str, JsonValue]:
    """Answer ``GET /v1/requests/{request_id}/run-admission``: may the next run start?

    \f

    Args:
        request_id (int): The request number.
        kind (str): The kind of work the run would do.
        budgets (BudgetService): Decides the admission.
        logger (Logger): Logger instance.

    Returns:
        Dict[str, JsonValue]: The decision, the turn limit of the kind and the status.
    """
    admission = await budgets.admit(request_id, kind)
    status = admission.status.model_dump(mode="json")
    status["request_id"] = status.pop("request")
    logger.info("Answered the run admission of request %d.", request_id)
    return {
        "request_id": admission.request,
        "kind": admission.work_kind,
        "decision": admission.decision.value,
        "turn_limit": admission.turn_limit,
        "status": status,
    }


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
) -> Dict[str, JsonValue]:
    """Answer ``GET /v1/budget-notices``: one page of notices, newest first.

    \f

    Args:
        budgets (BudgetService): Lists the notices.
        logger (Logger): Logger instance.
        page (int): The page, from the first.
        size (int): How many notices a page holds at most.

    Returns:
        Dict[str, JsonValue]: The items, the page, the size and the total.
    """
    every = await budgets.budget_repository.list_notices((0, BudgetService.NOTICES_LIMIT))
    start = (page - 1) * size
    items: List[JsonValue] = []
    for notice in every[start : start + size]:
        body = notice.model_dump(mode="json")
        body["request_id"] = body.pop("request")
        body["kind"] = body.pop("notice_kind")
        items.append(body)
    logger.info("Answered a page of %d notices.", len(items))
    return {"items": items, "page": page, "size": size, "total": len(every)}
