from __future__ import annotations

# Standard library imports
import subprocess
import sys
from pathlib import Path
from typing import List

# Third-party imports
import pytest

COMMAND = Path(__file__).resolve().parents[4] / ".claude" / "scripts" / "layout" / "move_services.py"

TREE = {
    "backend/services/platform/Dockerfile": "FROM scratch\n",
    "backend/services/platform/README.md": "# Platform\n\n[docs](../../../docs/a.md)\n",
    "docs/a.md": "See backend/services/platform/x.\n",
}


class TestMoveServicesCommand:
    @pytest.fixture
    def a_root(self, tmp_path: Path) -> Path:
        for name, text in TREE.items():
            (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / name).write_text(text, encoding="utf-8")
        return tmp_path

    def run_command(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(COMMAND), *args], capture_output=True, text=True, encoding="utf-8", check=False
        )

    def test_a_tree_with_nothing_left_exits_zero_and_prints_each_move(self, a_root: Path) -> None:
        result = self.run_command("--root", str(a_root))
        assert result.returncode == 0, result.stderr
        assert "moved backend/services/platform -> backend/platform" in result.stdout
        assert (a_root / "backend/platform/Dockerfile").is_file()
        assert (a_root / "docs/a.md").read_text(encoding="utf-8") == "See backend/platform/x.\n"

    def test_a_second_run_moves_nothing_and_exits_zero(self, a_root: Path) -> None:
        self.run_command("--root", str(a_root))
        result = self.run_command("--root", str(a_root))
        assert result.returncode == 0, result.stderr
        assert "moved " not in result.stdout

    def test_a_line_that_remains_exits_one_and_is_printed(self, a_root: Path) -> None:
        (a_root / "docs/b.md").write_text("the `backend/services` folder\n", encoding="utf-8")
        result = self.run_command("--root", str(a_root))
        assert result.returncode == 1
        assert "docs/b.md:1: the `backend/services` folder" in result.stdout

    def test_an_existing_target_exits_one_with_the_message_on_stderr(self, a_root: Path) -> None:
        (a_root / "backend/platform").mkdir()
        result = self.run_command("--root", str(a_root))
        assert result.returncode == 1
        assert result.stderr.strip()
        assert (a_root / "backend/services/platform/Dockerfile").is_file()

    @pytest.mark.parametrize("args", [["--unknown"], ["--root"], ["--skip"]])
    def test_wrong_arguments_exit_two_with_the_usage_on_stderr(self, args: List[str]) -> None:
        result = self.run_command(*args)
        assert result.returncode == 2
        assert "usage: move_services.py" in result.stderr

    def test_a_skipped_file_is_left_untouched(self, a_root: Path) -> None:
        self.run_command("--root", str(a_root), "--skip", "docs/a.md")
        assert (a_root / "docs/a.md").read_text(encoding="utf-8") == "See backend/services/platform/x.\n"
