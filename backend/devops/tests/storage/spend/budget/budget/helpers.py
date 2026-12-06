from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal

from erp_models.records.spend.request_budget.request_budget import RequestBudget

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


def a_budget(request: int = 7, amount: str = "250.00", minute: int = 0) -> RequestBudget:
    return RequestBudget(
        request=request,
        amount_eur=Decimal(amount),
        set_by="maintainer-1",
        set_at=START + timedelta(minutes=minute),
    )
