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


class TestBudgetFailures:
    def a_repository(self, tmp_path: Path) -> BudgetRepository:
        return BudgetRepository(tmp_path / "budgets.jsonl", tmp_path / "notices.jsonl")

    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_stored_budget_line_that_does_not_validate_is_refused_with_its_cause(
        self, tmp_path: Path, line: str
    ) -> None:
        (tmp_path / "budgets.jsonl").write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEBudgetRequestStorageError) as raised:
            await self.a_repository(tmp_path).read(7)

        assert raised.value.__cause__ is not None

    async def test_a_folder_at_budgets_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        (tmp_path / "budgets.jsonl").mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await self.a_repository(tmp_path).list(7)

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")
        repository = BudgetRepository(parent / "budgets.jsonl", parent / "notices.jsonl")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await repository.create(a_budget())
