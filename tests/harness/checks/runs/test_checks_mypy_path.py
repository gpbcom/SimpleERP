"""mypy sees each source folder as a module root, as CI does: a file is never found under two module names (TKT-6)."""

from __future__ import annotations

# Standard library imports
import os
from pathlib import Path
from typing import Dict, List, Tuple

# First-party imports
from erp_harness.checks.kinds.python_checks import PythonChecks
from erp_harness.checks.ticket_checks import TicketChecks
from tests.harness.checks.recording_commands import RecordingCommands
from tests.harness.checks.runs.test_checks_python import tree

SOURCES = ("backend/models/src", "backend/shared/lifecycle/src", "sdk/src")


def python_calls(root: Path) -> List[Tuple[List[str], Dict[str, str]]]:
    """Return every command ``checks.py`` runs for a changed test of ``root``, each with the environment it adds."""
    runner = RecordingCommands()
    PythonChecks().apply(TicketChecks("T9.03", root, runner=runner, repository=root), ["tests/a/test_a.py"])
    return runner.calls


def mypy_run(root: Path) -> Tuple[List[str], Dict[str, str]]:
    """Return the mypy command ``checks.py`` runs on ``root`` and the environment it adds."""
    return next(entry for entry in python_calls(root) if "mypy" in entry[0])


class TestChecksMypyPath:
    def test_mypy_runs_with_every_source_folder_as_a_module_root(self, tmp_path: Path) -> None:
        command, env = mypy_run(tree(tmp_path, *SOURCES))
        roots = env["MYPYPATH"].split(os.pathsep)
        assert set(SOURCES) <= set(roots)
        assert roots == [word for word in command if word.endswith("/src")]

    def test_mypy_still_checks_every_source_folder(self, tmp_path: Path) -> None:
        command, _ = mypy_run(tree(tmp_path, *SOURCES))
        assert set(SOURCES) <= set(command)

    def test_mypy_and_pytest_run_with_every_workspace_member_installed(self, tmp_path: Path) -> None:
        tree(tmp_path, *SOURCES)
        calls = [command for command, _ in python_calls(tmp_path)]
        for tool in ("mypy", "pytest"):
            command = next(c for c in calls if c[2:3] == [tool] or tool in c)
            assert command[:3] == ["uv", "run", "--all-packages"], command
