from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List, Tuple

# Third-party imports
import pytest

# First-party imports
from erp_harness.checks.kinds.python_checks import PythonChecks
from erp_harness.checks.kinds.python_packages import PythonPackages
from erp_harness.checks.ticket_checks import TicketChecks
from tests.harness.checks.recording_commands import RecordingCommands

BACKEND_FILE = "backend/sales/src/erp_sales/service/quotes/quote.py"


def python_run(root: Path, changed: List[str]) -> Tuple[List[List[str]], List[str]]:
    for name in changed:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("", encoding="utf-8")
    (root / "backend/sales/src").mkdir(parents=True, exist_ok=True)
    (root / "backend/sales/Dockerfile").write_text("", encoding="utf-8")
    (root / "tests").mkdir(exist_ok=True)
    runner = RecordingCommands()
    checks = TicketChecks("T9.03", root, runner=runner, repository=root)
    PythonChecks().apply(checks, changed)
    return runner.commands, checks.not_applicable


class TestChecksHarnessPython:
    @pytest.mark.parametrize(
        "changed",
        [
            ".claude/scripts/erp_harness/checks/kinds/python_checks.py",
            ".claude/hooks/some_hook.py",
            ".claude/skills/ticket/scripts/check_plan.py",
            ".github/scripts/erp_ci/changes/change_selector.py",
        ],
    )
    def test_a_harness_or_ci_change_runs_ruff_format_and_the_repository_tests_as_ci_does(
        self, tmp_path: Path, changed: str
    ) -> None:
        commands, _ = python_run(tmp_path, [changed])
        assert ["uv", "run", "ruff", "check", changed] in commands
        assert ["uv", "run", "ruff", "format", "--check", changed] in commands
        assert [
            "uv",
            "run",
            "--all-packages",
            "pytest",
            "tests",
            "-q",
            "-n",
            "2",
            *PythonPackages.ASSERTIONS_IN_FULL,
        ] in commands

    def test_a_harness_change_runs_no_mypy_and_no_package_tests_as_ci_does_not(self, tmp_path: Path) -> None:
        commands, skipped = python_run(tmp_path, [".claude/scripts/erp_harness/x.py"])
        assert not any("mypy" in command for command in commands)
        assert any(entry.startswith("mypy: not run") for entry in skipped)
        assert [command[4] for command in commands if command[3:4] == ["pytest"]] == ["tests"]

    def test_a_backend_change_runs_none_of_the_harness_commands(self, tmp_path: Path) -> None:
        commands, _ = python_run(tmp_path, [BACKEND_FILE])
        assert ["uv", "run", "ruff", "check", BACKEND_FILE] in commands
        assert not any(".claude" in part or ".github" in part for command in commands for part in command)

    def test_a_change_of_both_runs_mypy_on_the_project_sources_only(self, tmp_path: Path) -> None:
        commands, _ = python_run(tmp_path, [BACKEND_FILE, ".claude/scripts/erp_harness/x.py"])
        mypy = next(command for command in commands if "mypy" in command)
        assert "backend/sales/src" in mypy
        assert ["uv", "run", "ruff", "check", BACKEND_FILE, ".claude/scripts/erp_harness/x.py"] in commands

    def test_a_change_with_no_python_file_runs_nothing(self, tmp_path: Path) -> None:
        commands, skipped = python_run(tmp_path, [".claude/rules/tickets.md"])
        assert commands == []
        assert skipped == ["python: no Python project file changed"]
