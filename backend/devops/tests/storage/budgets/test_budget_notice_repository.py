from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.budgets.enums import BudgetNoticeKind
from erp_devops.storage.budgets.budget_notice_repository import BudgetNoticeRepository
from erp_devops.storage.budgets.exceptions import SEBudgetStorageError
from erp_devops.storage.exceptions import SEJsonLinesFileUnreadableError
from tests.storage.budgets.helpers import a_notice


class TestBudgetNoticeRepository:
    def a_repository(self, tmp_path: Path) -> BudgetNoticeRepository:
        return BudgetNoticeRepository(tmp_path / "notices.jsonl")

    async def test_a_new_notice_is_added(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).add(a_notice()) is True

    async def test_the_same_notice_is_added_only_once(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.add(a_notice())

        added = await repository.add(a_notice(minute=5))

        assert added is False
        assert len(await repository.newest(0, 10)) == 1

    @pytest.mark.parametrize(
        ("request_number", "kind", "threshold_pct"),
        [
            (8, BudgetNoticeKind.WARNING, 80),
            (7, BudgetNoticeKind.REACHED, 80),
            (7, BudgetNoticeKind.WARNING, 90),
        ],
    )
    async def test_a_notice_differing_by_request_kind_or_threshold_is_added(
        self, tmp_path: Path, request_number: int, kind: BudgetNoticeKind, threshold_pct: int
    ) -> None:
        repository = self.a_repository(tmp_path)
        await repository.add(a_notice(request=7, kind=BudgetNoticeKind.WARNING, threshold_pct=80))

        added = await repository.add(a_notice(request=request_number, kind=kind, threshold_pct=threshold_pct))

        assert added is True
        assert len(await repository.newest(0, 10)) == 2

    async def test_a_notice_of_a_raised_budget_is_added_again(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.add(a_notice(amount="250.00"))

        added = await repository.add(a_notice(amount="500.00", minute=5))

        assert added is True
        assert len(await repository.newest(0, 10)) == 2

    async def test_a_refused_duplicate_is_not_stored(self, tmp_path: Path) -> None:
        path = tmp_path / "notices.jsonl"
        repository = BudgetNoticeRepository(path)
        await repository.add(a_notice())

        await repository.add(a_notice(minute=5))

        assert len(path.read_text(encoding="utf-8").splitlines()) == 1

    async def test_no_notice_lists_nothing(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).newest(0, 10) == []

    async def test_notices_are_listed_newest_first(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for minute, threshold in ((0, 50), (2, 70), (1, 80)):
            await repository.add(a_notice(threshold_pct=threshold, minute=minute))

        notices = await repository.newest(0, 10)

        assert [notice.threshold_pct for notice in notices] == [70, 80, 50]

    async def test_a_page_holds_the_size_asked_for(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in range(1, 8):
            await repository.add(a_notice(request=number, minute=number))

        notices = await repository.newest(0, 3)

        assert [notice.request for notice in notices] == [7, 6, 5]

    async def test_the_next_page_follows_the_first(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for number in range(1, 8):
            await repository.add(a_notice(request=number, minute=number))

        notices = await repository.newest(3, 3)

        assert [notice.request for notice in notices] == [4, 3, 2]

    async def test_a_page_past_the_end_is_empty(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.add(a_notice())

        assert await repository.newest(5, 3) == []

    async def test_the_notices_survive_a_new_repository_on_the_same_file(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).add(a_notice())

        assert await self.a_repository(tmp_path).add(a_notice()) is False

    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_stored_line_that_does_not_validate_is_refused_with_its_cause(
        self, tmp_path: Path, line: str
    ) -> None:
        path = tmp_path / "notices.jsonl"
        path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEBudgetStorageError) as raised:
            await BudgetNoticeRepository(path).newest(0, 10)

        assert raised.value.__cause__ is not None

    async def test_a_stored_line_that_does_not_validate_stops_an_add(self, tmp_path: Path) -> None:
        path = tmp_path / "notices.jsonl"
        path.write_text("not json\n", encoding="utf-8")

        with pytest.raises(SEBudgetStorageError):
            await BudgetNoticeRepository(path).add(a_notice())

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "notices.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await BudgetNoticeRepository(path).newest(0, 10)
