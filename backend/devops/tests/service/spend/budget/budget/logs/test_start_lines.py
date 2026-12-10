from __future__ import annotations

import logging
from datetime import UTC, datetime
from decimal import Decimal
from typing import Awaitable, Callable, List, Optional, Union

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget
from erp_models.schema.responses.spend.budget.run_admission import RunAdmission
from erp_models.schema.responses.spend.budget.status import BudgetStatus
from tests.service.spend.budget.helpers import REQUEST


class TestBudgetServiceStartLines:
    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize(
        "call",
        [
            lambda service: service.create(
                RequestBudget(
                    request=REQUEST,
                    amount_eur=Decimal("10.00"),
                    set_by="grace",
                    set_at=datetime(2026, 12, 1, tzinfo=UTC),
                )
            ),
            lambda service: service.get(REQUEST),
            lambda service: service.list(REQUEST),
            lambda service: service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER),
            lambda service: service.notices(REQUEST),
            lambda service: service.status(REQUEST),
            lambda service: service.evaluate(REQUEST),
            lambda service: service.admit(REQUEST, "triage-and-fix"),
        ],
        ids=["create", "get", "list", "set-budget", "notices", "status", "evaluate", "admit"],
    )
    async def test_a_public_method_logs_its_start_line_first(
        self,
        budget_service: BudgetService,
        caplog: pytest.LogCaptureFixture,
        call: Callable[
            [BudgetService],
            Awaitable[Union[RequestBudget, List[RequestBudget], List[BudgetNotice], BudgetStatus, RunAdmission, None]],
        ],
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await call(budget_service)

        self.assert_starts_first(caplog)

    @pytest.mark.parametrize(
        "call",
        [
            lambda service: service.update(REQUEST, NoPayload()),
            lambda service: service.delete(REQUEST),
        ],
        ids=["update", "delete"],
    )
    async def test_an_unsupported_operation_logs_its_start_line_first_and_is_refused(
        self,
        budget_service: BudgetService,
        caplog: pytest.LogCaptureFixture,
        call: Callable[[BudgetService], Awaitable[Optional[RequestBudget]]],
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await call(budget_service)

        self.assert_starts_first(caplog)
