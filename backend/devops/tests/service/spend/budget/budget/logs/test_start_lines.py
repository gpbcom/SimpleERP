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
from erp_models.schema.responses.spend.budget.notice_page import BudgetNoticePage
from erp_models.schema.responses.spend.budget.run_admission import RunAdmission
from erp_models.schema.responses.spend.budget.status import BudgetStatus
from tests.service.spend.budget.helpers import REQUEST


class TestBudgetServiceStartLines:
    """The tests of the first log line of every public method of the budget service."""

    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        """Assert that the first captured log record is an ``INFO`` line that starts with ``Start``.

        Args:
            caplog (pytest.LogCaptureFixture): The captured log records.
        """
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
            lambda service: service.list_notices(1, 10),
            lambda service: service.status(REQUEST),
            lambda service: service.evaluate(REQUEST),
            lambda service: service.admit(REQUEST, "triage-and-fix"),
        ],
        ids=["create", "get", "list", "set-budget", "notices", "list-notices", "status", "evaluate", "admit"],
    )
    async def test_a_public_method_logs_its_start_line_first(
        self,
        budget_service: BudgetService,
        caplog: pytest.LogCaptureFixture,
        call: Callable[
            [BudgetService],
            Awaitable[
                Union[
                    RequestBudget,
                    List[RequestBudget],
                    List[BudgetNotice],
                    BudgetNoticePage,
                    BudgetStatus,
                    RunAdmission,
                    None,
                ]
            ],
        ],
    ) -> None:
        """Check that each public method of the service writes an ``INFO`` start line before any other record.

        Args:
            budget_service (BudgetService): The service under test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            call (Callable[[BudgetService], Awaitable[Union[RequestBudget, List[RequestBudget], List[BudgetNotice],
                BudgetNoticePage, BudgetStatus, RunAdmission, None]]]): The call of one public method.
        """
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
        """Check that ``update`` and ``delete`` write the start line first, then raise the not supported error.

        Args:
            budget_service (BudgetService): The service under test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            call (Callable[[BudgetService], Awaitable[Optional[RequestBudget]]]): The call of one unsupported method.
        """
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await call(budget_service)

        self.assert_starts_first(caplog)
