from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import List

from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


def a_budget(request: int = 7, amount: str = "250.00", minute: int = 0) -> RequestBudget:
    """Build the budget of a request, set by a maintainer some minutes after the start.

    Args:
        request (int): The request of the budget.
        amount (str): The amount in euros.
        minute (int): The minutes after the start at which the budget is set.

    Returns:
        RequestBudget: The budget.
    """
    return RequestBudget(
        request=request,
        amount_eur=Decimal(amount),
        set_by="maintainer-1",
        set_at=START + timedelta(minutes=minute),
    )


def a_notice(
    request: int = 7,
    kind: BudgetNoticeKind = BudgetNoticeKind.WARNING,
    threshold_pct: int = 80,
    minute: int = 0,
    amount: str = "250.00",
) -> BudgetNotice:
    """Build the notice of a request that has spent 200 euros, some minutes after the start.

    Args:
        request (int): The request of the notice.
        kind (BudgetNoticeKind): The kind of the notice.
        threshold_pct (int): The threshold in per cent.
        minute (int): The minutes after the start at which the notice is raised.
        amount (str): The amount of the budget in euros.

    Returns:
        BudgetNotice: The notice.
    """
    return BudgetNotice(
        request=request,
        notice_kind=kind,
        threshold_pct=threshold_pct,
        spent_eur=Decimal("200.00"),
        amount_eur=Decimal(amount),
        raised_at=START + timedelta(minutes=minute),
    )


def many_notices(count: int, request: int = 7) -> List[BudgetNotice]:
    """Build notices that differ by their time and their budget amount.

    Args:
        count (int): The number of notices.
        request (int): The request of the notices.

    Returns:
        List[BudgetNotice]: The notices.
    """
    return [a_notice(request=request, minute=index, amount=f"{index + 1}.00") for index in range(count)]


async def store_budgets(repository: BudgetRepository, requests: List[int]) -> None:
    """Store a default budget for each request.

    Args:
        repository (BudgetRepository): The repository that stores the budgets.
        requests (List[int]): The requests that get a budget.
    """
    for request in requests:
        await repository.create(a_budget(request=request))
