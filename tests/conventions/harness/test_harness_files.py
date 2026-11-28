"""The backlog of harness files not converted yet is the harness entries of the ruff per-file ignores (TKT-33)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

from tests.conventions.harness.harness_files import HarnessFiles


class TestHarnessFiles:
    LOOSE: ClassVar[str] = '["D", "N", "PT", "SIM", "B", "RUF", "G", "E501"]'
    FILES: ClassVar[Dict[str, str]] = {
        ".claude/hooks/guard.py": "",
        ".claude/scripts/tickets/tickets.py": "",
        ".claude/scripts/erp_harness/tickets/ticket_reader.py": "",
        ".claude/skills/ticket/scripts/check.py": "",
        ".claude/worktrees/other/.claude/hooks/guard.py": "",
        ".claude/agents/notes.py": "",
        ".github/scripts/close_done.py": "",
        ".github/scripts/erp_ci/issues/issue_closer.py": "",
        "tests/harness/test_guard.py": "",
    }

    def write(self, root: Path, ignores: str) -> HarnessFiles:
        files = {**self.FILES, "pyproject.toml": f'[tool.ruff.lint.per-file-ignores]\n"tests/**" = ["D"]\n{ignores}'}
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return HarnessFiles(root)

    def names(self, root: Path, harness: HarnessFiles) -> List[str]:
        return [path.relative_to(root).as_posix() for path in harness.converted()]

    def test_every_harness_file_is_found_and_nothing_else(self, tmp_path: Path) -> None:
        harness = self.write(tmp_path, "")
        assert [path.relative_to(tmp_path).as_posix() for path in harness.all_files()] == [
            ".claude/hooks/guard.py",
            ".claude/scripts/erp_harness/tickets/ticket_reader.py",
            ".claude/scripts/tickets/tickets.py",
            ".claude/skills/ticket/scripts/check.py",
            ".github/scripts/close_done.py",
            ".github/scripts/erp_ci/issues/issue_closer.py",
        ]

    def test_a_file_of_the_backlog_is_not_judged_until_its_line_is_removed(self, tmp_path: Path) -> None:
        harness = self.write(
            tmp_path, f'".claude/hooks/guard.py" = {self.LOOSE}\n".github/scripts/close_done.py" = []\n'
        )
        assert ".claude/hooks/guard.py" not in self.names(tmp_path, harness)
        assert ".github/scripts/close_done.py" not in self.names(tmp_path, harness)
        assert ".claude/scripts/tickets/tickets.py" in self.names(tmp_path, harness)
        assert harness.stale_backlog() == []

    def test_an_entry_that_names_no_command_file_is_stale(self, tmp_path: Path) -> None:
        entries = (
            f'".claude/hooks/gone.py" = {self.LOOSE}\n".claude/**" = {self.LOOSE}\n'
            f'".claude/scripts/erp_harness/tickets/ticket_reader.py" = {self.LOOSE}\n'
        )
        assert self.write(tmp_path, entries).stale_backlog() == [
            ".claude/**",
            ".claude/hooks/gone.py",
            ".claude/scripts/erp_harness/tickets/ticket_reader.py",
        ]

    def test_an_entry_that_loosens_more_than_the_others_is_found(self, tmp_path: Path) -> None:
        entries = f'".claude/hooks/guard.py" = {self.LOOSE}\n".claude/scripts/tickets/tickets.py" = ["D", "F"]\n'
        assert self.write(tmp_path, entries).uneven_backlog() == [
            ".claude/scripts/tickets/tickets.py ignores ['D', 'F'], not "
            "['D', 'N', 'PT', 'SIM', 'B', 'RUF', 'G', 'E501']"
        ]

    def test_a_tree_without_a_manifest_has_no_backlog(self, tmp_path: Path) -> None:
        assert HarnessFiles(tmp_path).backlog() == {}

    def test_package_and_command_files_are_told_apart(self, tmp_path: Path) -> None:
        harness = self.write(tmp_path, "")
        assert harness.is_package_file(tmp_path / ".claude/scripts/erp_harness/tickets/ticket_reader.py")
        assert harness.is_package_file(tmp_path / ".github/scripts/erp_ci/issues/issue_closer.py")
        assert harness.is_command_file(tmp_path / ".claude/scripts/tickets/tickets.py")
        assert harness.is_command_file(tmp_path / ".github/scripts/close_done.py")
