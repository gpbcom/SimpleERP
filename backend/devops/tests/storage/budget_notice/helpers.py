from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal

from erp_devops.models.budgets.budget_notice import BudgetNotice
from erp_devops.models.budgets.enums import BudgetNoticeKind
from erp_devops.models.request_budgets.request_budget import RequestBudget

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


def a_budget(request: int = 7, amount: str = "250.00", minute: int = 0) -> RequestBudget:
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
    return BudgetNotice(
        request=request,
        notice_kind=kind,
        threshold_pct=threshold_pct,
        spent_eur=Decimal("200.00"),
        amount_eur=Decimal(amount),
        raised_at=START + timedelta(minutes=minute),
    )
