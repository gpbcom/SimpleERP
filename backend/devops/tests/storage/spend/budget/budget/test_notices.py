from __future__ import annotations

from decimal import Decimal
from typing import Tuple

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from tests.storage.spend.budget.budget.helpers import a_budget, a_notice, store_budgets


class TestBudgetNotices:
    """The tests of the budget notices of the budget repository."""

    @pytest.fixture
    async def repository(self, database: Database) -> BudgetRepository:
        """Build the budget repository on the database of the test, holding a budget for requests 7 and 8.

        Args:
            database (Database): The open database of the test.

        Returns:
            BudgetRepository: The repository.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, [7, 8])
        return repository

    async def test_a_new_notice_is_stored(self, repository: BudgetRepository) -> None:
        """Check that creating a new notice returns the notice.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        assert await repository.create(a_notice()) == a_notice()

    async def test_the_same_notice_is_stored_only_once(self, repository: BudgetRepository) -> None:
        """Check that creating the same notice again, later, leaves one notice.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        await repository.create(a_notice())

        await repository.create(a_notice(minute=5))

        assert len(await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10)) == 1

    async def test_the_second_time_the_stored_notice_is_returned(self, repository: BudgetRepository) -> None:
        """Check that creating the same notice again returns the notice stored the first time.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        stored = await repository.create(a_notice())

        assert await repository.create(a_notice(minute=5)) == stored

    @pytest.mark.parametrize(
        ("request_number", "kind", "threshold_pct"),
        [
            (8, BudgetNoticeKind.WARNING, 80),
            (7, BudgetNoticeKind.REACHED, 80),
            (7, BudgetNoticeKind.WARNING, 90),
        ],
    )
    async def test_a_notice_differing_by_request_kind_or_threshold_is_stored(
        self, repository: BudgetRepository, request_number: int, kind: BudgetNoticeKind, threshold_pct: int
    ) -> None:
        """Check that a notice that differs by request, kind or threshold is stored as a second one.

        Args:
            repository (BudgetRepository): The budget repository under test.
            request_number (int): The request of the second notice.
            kind (BudgetNoticeKind): The kind of the second notice.
            threshold_pct (int): The threshold of the second notice.
        """
        await repository.create(a_notice(request=7, kind=BudgetNoticeKind.WARNING, threshold_pct=80))

        await repository.create(a_notice(request=request_number, kind=kind, threshold_pct=threshold_pct))

        assert len(await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10)) == 2

    async def test_a_notice_of_a_raised_budget_is_stored_again(self, repository: BudgetRepository) -> None:
        """Check that a notice for a higher budget amount is stored as a second one.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        await repository.create(a_notice(amount="250.00"))

        await repository.create(a_notice(amount="500.00", minute=5))

        assert len(await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10)) == 2

    async def test_a_stored_notice_is_read_by_its_key(self, repository: BudgetRepository) -> None:
        """Check that a stored notice is read back by its request, kind, threshold and amount.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        notice = a_notice()
        await repository.create(notice)

        found = await repository.read(
            record=BudgetRecord.NOTICE,
            request=7,
            kind=BudgetNoticeKind.WARNING,
            threshold_pct=80,
            amount_eur=Decimal("250.00"),
        )

        assert found == notice

    @pytest.mark.parametrize(
        "key",
        [
            (8, BudgetNoticeKind.WARNING, 80, Decimal("250.00")),
            (7, BudgetNoticeKind.REACHED, 80, Decimal("250.00")),
            (7, BudgetNoticeKind.WARNING, 90, Decimal("250.00")),
            (7, BudgetNoticeKind.WARNING, 80, Decimal("500.00")),
        ],
    )
    async def test_a_notice_never_stored_is_not_found(
        self, repository: BudgetRepository, key: Tuple[int, BudgetNoticeKind, int, Decimal]
    ) -> None:
        """Check that a key that differs from the stored notice by one part finds nothing.

        Args:
            repository (BudgetRepository): The budget repository under test.
            key (Tuple[int, BudgetNoticeKind, int, Decimal]): The key of the notice looked for.
        """
        await repository.create(a_notice())

        assert (
            await repository.read(
                record=BudgetRecord.NOTICE, request=key[0], kind=key[1], threshold_pct=key[2], amount_eur=key[3]
            )
            is None
        )

    async def test_no_notice_lists_nothing(self, repository: BudgetRepository) -> None:
        """Check that with no notice the list is empty.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        assert await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10) == []

    async def test_notices_are_listed_newest_first(self, repository: BudgetRepository) -> None:
        """Check that the notices are listed with the latest raised first.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        for minute, threshold in ((0, 50), (2, 70), (1, 80)):
            await repository.create(a_notice(threshold_pct=threshold, minute=minute))

        notices = await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10)

        assert [notice.threshold_pct for notice in notices] == [70, 80, 50]

    async def test_a_page_holds_the_size_asked_for(self, database: Database) -> None:
        """Check that the first page holds the three newest notices of seven.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, list(range(1, 8)))
        for number in range(1, 8):
            await repository.create(a_notice(request=number, minute=number))

        notices = await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=3)

        assert [notice.request for notice in notices] == [7, 6, 5]

    async def test_the_next_page_follows_the_first(self, database: Database) -> None:
        """Check that the page at offset three holds the next three notices.

        Args:
            database (Database): The open database of the test.
        """
        repository = BudgetRepository(database)
        await store_budgets(repository, list(range(1, 8)))
        for number in range(1, 8):
            await repository.create(a_notice(request=number, minute=number))

        notices = await repository.list(record=BudgetRecord.NOTICE, offset=3, limit=3)

        assert [notice.request for notice in notices] == [4, 3, 2]

    async def test_a_page_past_the_end_is_empty(self, repository: BudgetRepository) -> None:
        """Check that a page past the last notice is empty.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        await repository.create(a_notice())

        assert await repository.list(record=BudgetRecord.NOTICE, offset=5, limit=3) == []

    async def test_the_notices_are_counted(self, repository: BudgetRepository) -> None:
        """Check that the count is zero with no notice, then two after two notices.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        assert await repository.read(record=BudgetRecord.NOTICE_COUNT) == 0

        await repository.create(a_notice())
        await repository.create(a_notice(request=8))

        assert await repository.read(record=BudgetRecord.NOTICE_COUNT) == 2

    async def test_the_notices_of_one_request_are_listed_oldest_first(self, repository: BudgetRepository) -> None:
        """Check that the notices of one request are listed oldest first and those of another request are left out.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        for minute, threshold in ((0, 50), (2, 70), (1, 80)):
            await repository.create(a_notice(threshold_pct=threshold, minute=minute))
        await repository.create(a_notice(request=8, minute=3))

        notices = await repository.list(record=BudgetRecord.REQUEST_NOTICE, request=7)

        assert [notice.threshold_pct for notice in notices] == [50, 80, 70]

    async def test_the_notices_survive_a_new_repository_on_the_same_database(
        self, database: Database, repository: BudgetRepository
    ) -> None:
        """Check that a new repository on the same database sees the stored notice and stores no second copy.

        Args:
            database (Database): The open database of the test.
            repository (BudgetRepository): The budget repository under test.
        """
        await repository.create(a_notice())

        await BudgetRepository(database).create(a_notice())

        assert len(await BudgetRepository(database).list(record=BudgetRecord.NOTICE, offset=0, limit=10)) == 1

    async def test_notices_and_budgets_stay_apart(self, repository: BudgetRepository) -> None:
        """Check that storing a notice leaves the budget unchanged and the notice list holds one notice.

        Args:
            repository (BudgetRepository): The budget repository under test.
        """
        await repository.create(a_notice())

        assert await repository.read(7) == a_budget()
        assert len(await repository.list(record=BudgetRecord.NOTICE, offset=0, limit=10)) == 1
