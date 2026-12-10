from __future__ import annotations

import logging
from decimal import Decimal
from pathlib import Path
from typing import Awaitable, Callable, List, Optional, Union

import pytest

from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget
from tests.storage.spend.budget.budget.helpers import START, a_budget


class TestBudgetRepositoryStartLines:
    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.fixture
    def repository(self, tmp_path: Path) -> BudgetRepository:
        return BudgetRepository(tmp_path / "budgets.jsonl", tmp_path / "notices.jsonl")

    @pytest.mark.parametrize(
        "call",
        [
            lambda repository: repository.create(a_budget()),
            lambda repository: repository.read(7),
            lambda repository: repository.list(7),
            lambda repository: repository.read_notice((7, BudgetNoticeKind.WARNING, 80, Decimal("250.00"))),
            lambda repository: repository.list_notices((0, 10)),
            lambda repository: repository.create_notice(
                BudgetNotice(
                    request=7,
                    notice_kind=BudgetNoticeKind.WARNING,
                    threshold_pct=80,
                    spent_eur=Decimal("200.00"),
                    amount_eur=Decimal("250.00"),
                    raised_at=START,
                )
            ),
        ],
        ids=["create", "read", "list", "read-notice", "list-notices", "create-notice"],
    )
    async def test_a_public_method_logs_its_start_line_first(
        self,
        repository: BudgetRepository,
        caplog: pytest.LogCaptureFixture,
        call: Callable[
            [BudgetRepository],
            Awaitable[Union[RequestBudget, List[RequestBudget], BudgetNotice, List[BudgetNotice], None]],
        ],
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await call(repository)

        self.assert_starts_first(caplog)

    @pytest.mark.parametrize(
        "call",
        [lambda repository: repository.update(7, NoPayload()), lambda repository: repository.delete(7)],
        ids=["update", "delete"],
    )
    async def test_an_unsupported_operation_logs_its_start_line_first_and_is_refused(
        self,
        repository: BudgetRepository,
        caplog: pytest.LogCaptureFixture,
        call: Callable[[BudgetRepository], Awaitable[Optional[RequestBudget]]],
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await call(repository)

        self.assert_starts_first(caplog)
