from __future__ import annotations

import logging
from decimal import Decimal
from typing import Awaitable, Callable, List, Optional, Union

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget
from tests.storage.spend.budget.budget.helpers import a_budget, a_notice, store_budgets


class TestBudgetRepositoryStartLines:
    """The tests of the start line that every public method of the budget repository logs first."""

    def assert_starts_first(self, caplog: pytest.LogCaptureFixture) -> None:
        """Assert that the first record is an ``INFO`` line that starts with ``Start ``.

        Args:
            caplog (pytest.LogCaptureFixture): The captured logs.
        """
        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    @pytest.fixture
    async def repository(self, database: Database) -> BudgetRepository:
        """Build the budget repository on the database of the test, holding a budget for request 8.

        Args:
            database (Database): The open database of the test.

        Returns:
            BudgetRepository: The repository.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, [8])
        return repository

    @pytest.mark.parametrize(
        "call",
        [
            lambda repository: repository.create(a_budget()),
            lambda repository: repository.read(7),
            lambda repository: repository.list(7),
            lambda repository: repository.read(
                record=BudgetRecord.NOTICE,
                request=7,
                kind=BudgetNoticeKind.WARNING,
                threshold_pct=80,
                amount_eur=Decimal("250.00"),
            ),
            lambda repository: repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10),
            lambda repository: repository.read(record=BudgetRecord.NOTICE_COUNT),
            lambda repository: repository.list(record=BudgetRecord.REQUEST_NOTICE, request=8),
            lambda repository: repository.create(a_notice(request=8)),
            lambda repository: repository.create([a_notice(request=8)]),
        ],
        ids=[
            "create",
            "read",
            "list",
            "read-notice",
            "list-notices",
            "read-notice-count",
            "list-request-notices",
            "create-notice",
            "create-notices",
        ],
    )
    async def test_a_public_method_logs_its_start_line_first(
        self,
        repository: BudgetRepository,
        caplog: pytest.LogCaptureFixture,
        call: Callable[
            [BudgetRepository],
            Awaitable[Union[RequestBudget, List[RequestBudget], BudgetNotice, List[BudgetNotice], int, None]],
        ],
    ) -> None:
        """Check that each supported public method logs an ``INFO`` start line as its first record.

        Args:
            repository (BudgetRepository): The budget repository under test.
            caplog (pytest.LogCaptureFixture): The captured logs.
            call (Callable): The call made on the repository, which returns an awaitable.
        """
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
        """Check that updating or deleting logs the start line first, then raises ``SEOperationNotSupportedError``.

        Args:
            repository (BudgetRepository): The budget repository under test.
            caplog (pytest.LogCaptureFixture): The captured logs.
            call (Callable[[BudgetRepository], Awaitable[Optional[RequestBudget]]]): The call made on the repository.
        """
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await call(repository)

        self.assert_starts_first(caplog)
