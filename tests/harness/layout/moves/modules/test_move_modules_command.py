from __future__ import annotations

# Standard library imports
import subprocess
import sys
from pathlib import Path
from typing import ClassVar, Dict, List

# Third-party imports
import pytest

COMMAND = Path(__file__).resolve().parents[5] / ".claude" / "scripts" / "layout" / "move_modules.py"


class TestMoveModulesCommand:
    TREE: ClassVar[Dict[str, str]] = {
        "backend/shared/context/src/erp_context/__init__.py": "",
        "backend/shared/context/src/erp_context/user.py": "class User:\n    pass\n",
        "backend/models/src/erp_models/__init__.py": "",
        "backend/billing/src/erp_billing/invoice.py": "from erp_context.user import User\n",
    }
    PLAN: ClassVar[str] = (
        "moves:\n"
        "  - from: backend/shared/context/src/erp_context/user.py\n"
        "    to: backend/models/src/erp_models/context/user.py\n"
    )
    PENDING_LINE: ClassVar[str] = (
        "backend/shared/context/src/erp_context/user.py -> backend/models/src/erp_models/context/user.py"
    )

    @pytest.fixture
    def a_root(self, tmp_path: Path) -> Path:
        for name, text in {**self.TREE, "plan.yaml": self.PLAN}.items():
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text(text, encoding="utf-8")
        return tmp_path

    def run_command(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(COMMAND), *args], capture_output=True, text=True, encoding="utf-8", check=False
        )

    def test_apply_prints_each_changed_path_and_exits_zero(self, a_root: Path) -> None:
        result = self.run_command("plan.yaml", "--root", str(a_root))
        assert result.returncode == 0, result.stderr
        lines = result.stdout.splitlines()
        assert "backend/models/src/erp_models/context/user.py" in lines
        assert "backend/billing/src/erp_billing/invoice.py" in lines
        invoice = (a_root / "backend/billing/src/erp_billing/invoice.py").read_text(encoding="utf-8")
        assert invoice == "from erp_models.context.user import User\n"

    def test_an_absolute_plan_path_is_read_as_it_is(self, a_root: Path) -> None:
        result = self.run_command(str(a_root / "plan.yaml"), "--root", str(a_root))
        assert result.returncode == 0, result.stderr
        assert (a_root / "backend/models/src/erp_models/context/user.py").is_file()

    def test_check_prints_each_pending_move_exits_one_and_changes_nothing(self, a_root: Path) -> None:
        result = self.run_command("plan.yaml", "--root", str(a_root), "--check")
        assert result.returncode == 1
        assert self.PENDING_LINE in result.stdout.splitlines()
        assert (a_root / "backend/shared/context/src/erp_context/user.py").is_file()
        assert not (a_root / "backend/models/src/erp_models/context").exists()

    def test_check_exits_zero_once_the_moves_are_applied(self, a_root: Path) -> None:
        self.run_command("plan.yaml", "--root", str(a_root))
        result = self.run_command("plan.yaml", "--root", str(a_root), "--check")
        assert result.returncode == 0, result.stderr
        assert "->" not in result.stdout

    def test_a_second_apply_prints_nothing_and_exits_zero(self, a_root: Path) -> None:
        self.run_command("plan.yaml", "--root", str(a_root))
        result = self.run_command("plan.yaml", "--root", str(a_root))
        assert result.returncode == 0, result.stderr
        assert result.stdout.strip() == ""

    @pytest.mark.parametrize("text", ["moves: [unclosed\n", "other: 1\n", "moves:\n  - from: a\n"])
    def test_a_bad_plan_exits_one_with_a_message(self, a_root: Path, text: str) -> None:
        (a_root / "plan.yaml").write_text(text, encoding="utf-8")
        result = self.run_command("plan.yaml", "--root", str(a_root))
        assert result.returncode == 1
        assert (result.stdout + result.stderr).strip()

    def test_a_missing_plan_exits_one(self, a_root: Path) -> None:
        result = self.run_command("absent.yaml", "--root", str(a_root))
        assert result.returncode == 1

    def test_a_conflict_exits_one_and_moves_nothing(self, a_root: Path) -> None:
        (a_root / "backend/models/src/erp_models/context").mkdir()
        (a_root / "backend/models/src/erp_models/context/user.py").write_text("x = 1\n", encoding="utf-8")
        result = self.run_command("plan.yaml", "--root", str(a_root))
        assert result.returncode == 1
        assert (a_root / "backend/shared/context/src/erp_context/user.py").is_file()

    @pytest.mark.parametrize("args", [[], ["--unknown"], ["plan.yaml", "--root"], ["a.yaml", "b.yaml"]])
    def test_wrong_arguments_exit_two_with_the_usage_on_stderr(self, args: List[str]) -> None:
        result = self.run_command(*args)
        assert result.returncode == 2
        assert "usage: move_modules.py <plan.yaml> [--root <repo root>] [--check]" in result.stderr
