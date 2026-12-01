from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_harness.layout.models.exceptions import SEModuleMovePlanUnreadableError
from erp_harness.layout.models.module_move import ModuleMove
from erp_harness.layout.moves.module_move_plan_reader import ModuleMovePlanReader


class TestModuleMovePlanReader:
    def plan(self, tmp_path: Path, text: str) -> Path:
        path = tmp_path / "plan.yaml"
        path.write_text(text, encoding="utf-8")
        return path

    def test_a_valid_plan_keeps_the_order_of_its_moves(self, tmp_path: Path) -> None:
        path = self.plan(
            tmp_path,
            "moves:\n"
            "  - from: backend/b/src/erp_b/x.py\n"
            "    to: backend/models/src/erp_models/b/x.py\n"
            "  - from: backend/a/src/erp_a/y\n"
            "    to: backend/models/src/erp_models/a/y\n",
        )
        assert ModuleMovePlanReader().read(path) == [
            ModuleMove(source="backend/b/src/erp_b/x.py", target="backend/models/src/erp_models/b/x.py"),
            ModuleMove(source="backend/a/src/erp_a/y", target="backend/models/src/erp_models/a/y"),
        ]

    def test_a_missing_file_is_unreadable(self, tmp_path: Path) -> None:
        with pytest.raises(SEModuleMovePlanUnreadableError):
            ModuleMovePlanReader().read(tmp_path / "absent.yaml")

    @pytest.mark.parametrize(
        "text",
        [
            "moves: [unclosed\n",
            "just a string\n",
            "- from: a\n  to: b\n",
            "other:\n  - from: a\n    to: b\n",
            "moves: not-a-list\n",
            "moves:\n  - to: b\n",
            "moves:\n  - from: a\n",
            "moves:\n  - a\n",
            "moves:\n  - from: 1\n    to: b\n",
            "moves:\n  - from: a\n    to: [b]\n",
        ],
    )
    def test_a_file_that_is_not_a_plan_is_unreadable(self, tmp_path: Path, text: str) -> None:
        with pytest.raises(SEModuleMovePlanUnreadableError):
            ModuleMovePlanReader().read(self.plan(tmp_path, text))
