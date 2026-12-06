from __future__ import annotations

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from typing import Tuple

import pytest

from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.records.spend.budget_notice.budget_notice import BudgetNotice
from erp_models.records.spend.budget_notice.enums import BudgetNoticeKind
from erp_models.records.spend.request_budget.request_budget import RequestBudget


class TestBudgetNotices:
    START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)

    def a_budget(self, request: int = 7, amount: str = "250.00") -> RequestBudget:
        return RequestBudget(
            request=request,
            amount_eur=Decimal(amount),
            set_by="maintainer-1",
            set_at=self.START,
        )

    def a_notice(
        self,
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
            raised_at=self.START + timedelta(minutes=minute),
        )

    def a_repository(self, tmp_path: Path) -> BudgetRepository:
        return BudgetRepository(tmp_path / "budgets.jsonl", tmp_path / "notices.jsonl")

    async def test_a_new_notice_is_stored(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).create_notice(self.a_notice()) == self.a_notice()

    async def test_the_same_notice_is_stored_only_once(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_notice(self.a_notice())

        await repository.create_notice(self.a_notice(minute=5))

        assert len(await repository.list_notices((0, 10))) == 1

    @pytest.mark.parametrize(
        ("request_number", "kind", "threshold_pct"),
        [
            (8, BudgetNoticeKind.WARNING, 80),
            (7, BudgetNoticeKind.REACHED, 80),
            (7, BudgetNoticeKind.WARNING, 90),
        ],
    )
    async def test_a_notice_differing_by_request_kind_or_threshold_is_stored(
        self, tmp_path: Path, request_number: int, kind: BudgetNoticeKind, threshold_pct: int
    ) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_notice(self.a_notice(request=7, kind=BudgetNoticeKind.WARNING, threshold_pct=80))

        await repository.create_notice(self.a_notice(request=request_number, kind=kind, threshold_pct=threshold_pct))

        assert len(await repository.list_notices((0, 10))) == 2

    async def test_a_notice_of_a_raised_budget_is_stored_again(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_notice(self.a_notice(amount="250.00"))

        await repository.create_notice(self.a_notice(amount="500.00", minute=5))

        assert len(await repository.list_notices((0, 10))) == 2

    async def test_a_refused_duplicate_is_not_written_to_notices_path(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_notice(self.a_notice())

        await repository.create_notice(self.a_notice(minute=5))

        assert len((tmp_path / "notices.jsonl").read_text(encoding="utf-8").splitlines()) == 1

    async def test_a_stored_notice_is_read_by_its_key(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        notice = self.a_notice()
        await repository.create_notice(notice)

        found = await repository.read_notice((7, BudgetNoticeKind.WARNING, 80, Decimal("250.00")))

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
        self, tmp_path: Path, key: Tuple[int, BudgetNoticeKind, int, Decimal]
    ) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_notice(self.a_notice())

        assert await repository.read_notice(key) is None

    async def test_no_notice_lists_nothing(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).list_notices((0, 10)) == []

    async def test_notices_are_listed_newest_first(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for minute, threshold in ((0, 50), (2, 70), (1, 80)):
            await repository.create_notice(self.a_notice(threshold_pct=threshold, minute=minute))

        notices = await repository.list_notices((0, 10))

        assert [notice.threshold_pct for notice in notices] == [70, 80, 50]

    async def test_a_page_holds_the_size_asked_for(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in range(1, 8):
            await repository.create_notice(self.a_notice(request=number, minute=number))

        notices = await repository.list_notices((0, 3))

        assert [notice.request for notice in notices] == [7, 6, 5]

    async def test_the_next_page_follows_the_first(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in range(1, 8):
            await repository.create_notice(self.a_notice(request=number, minute=number))

        notices = await repository.list_notices((3, 3))

        assert [notice.request for notice in notices] == [4, 3, 2]

    async def test_a_page_past_the_end_is_empty(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_notice(self.a_notice())

        assert await repository.list_notices((5, 3)) == []

    async def test_the_notices_survive_a_new_repository_on_the_same_files(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).create_notice(self.a_notice())

        await self.a_repository(tmp_path).create_notice(self.a_notice())

        assert len(await self.a_repository(tmp_path).list_notices((0, 10))) == 1

    async def test_notices_write_nothing_to_budgets_path(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).create_notice(self.a_notice())

        assert not (tmp_path / "budgets.jsonl").exists()

    async def test_budgets_on_budgets_path_stay_apart_from_notices(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        budget = self.a_budget()
        await repository.create(budget)

        await repository.create_notice(self.a_notice())

        assert await repository.read(7) == budget
        assert len(await repository.list_notices((0, 10))) == 1
