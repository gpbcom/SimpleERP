from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.storage.budget.budget import BudgetRepository
from erp_devops.storage.budget.exceptions import SEBudgetRequestStorageError
from erp_devops.storage.json_lines.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from tests.storage.budget.budget.helpers import a_budget


class TestBudgetVersions:
    def a_repository(self, tmp_path: Path) -> BudgetRepository:
        return BudgetRepository(tmp_path / "budgets.jsonl", tmp_path / "notices.jsonl")

    async def test_a_request_without_a_budget_has_none(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).read(7) is None

    async def test_a_saved_budget_is_read_back(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        budget = a_budget()

        await repository.create(budget)

        assert await repository.read(7) == budget

    async def test_the_latest_budget_is_the_last_one_saved(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(a_budget(amount="100.00", minute=0))
        await repository.create(a_budget(amount="300.00", minute=1))

        latest = await repository.read(7)

        assert latest is not None
        assert str(latest.amount_eur) == "300.00"

    async def test_a_new_version_never_overwrites_the_old_one(self, tmp_path: Path) -> None:
        path = tmp_path / "budgets.jsonl"
        repository = BudgetRepository(path, path.with_name("notices.jsonl"))
        await repository.create(a_budget(amount="100.00", minute=0))
        first_line = path.read_text(encoding="utf-8").splitlines()[0]

        await repository.create(a_budget(amount="300.00", minute=1))

        lines = path.read_text(encoding="utf-8").splitlines()
        assert len(lines) == 2
        assert lines[0] == first_line

    async def test_the_history_is_oldest_first(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for minute, amount in ((0, "100.00"), (1, "200.00"), (2, "300.00")):
            await repository.create(a_budget(amount=amount, minute=minute))

        history = await repository.list(7)

        assert [str(budget.amount_eur) for budget in history] == ["100.00", "200.00", "300.00"]

    async def test_the_history_holds_the_versions_of_one_request_only(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(a_budget(request=7))
        await repository.create(a_budget(request=8))

        history = await repository.list(8)

        assert [budget.request for budget in history] == [8]

    async def test_a_request_without_a_budget_has_an_empty_history(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).list(7) == []

    async def test_the_latest_budget_is_found_per_request(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create(a_budget(request=7, amount="100.00"))
        await repository.create(a_budget(request=8, amount="900.00"))

        latest = await repository.read(7)

        assert latest is not None
        assert str(latest.amount_eur) == "100.00"

    async def test_the_budgets_survive_a_new_repository_on_the_same_file(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).create(a_budget())

        assert await self.a_repository(tmp_path).read(7) == a_budget()

    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_stored_line_that_does_not_validate_is_refused_with_its_cause(
        self, tmp_path: Path, line: str
    ) -> None:
        path = tmp_path / "budgets.jsonl"
        path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEBudgetRequestStorageError) as raised:
            await BudgetRepository(path, path.with_name("notices.jsonl")).read(7)

        assert raised.value.__cause__ is not None

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "budgets.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await BudgetRepository(path, path.with_name("notices.jsonl")).list(7)

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await BudgetRepository(parent / "budgets.jsonl", parent / "notices.jsonl").create(a_budget())
