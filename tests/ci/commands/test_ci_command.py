"""A CI command logs to stderr only, at the level ERP_CI_LOG_LEVEL names, so its stdout never changes."""

from __future__ import annotations

# Standard library imports
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
import pytest

# First-party imports
from erp_ci.commands.ci_command import CiCommand

ROOT = Path(__file__).resolve().parents[3]


class TestCiCommand:
    SCRIPT = ".github/scripts/releases/release_notes.py"
    VARIABLE = "ERP_CI_LOG_LEVEL"

    def run(self, level: Optional[str], *args: str) -> subprocess.CompletedProcess[str]:
        env: Dict[str, str] = {key: value for key, value in os.environ.items() if key != self.VARIABLE}
        if level is not None:
            env[self.VARIABLE] = level
        command: List[str] = [sys.executable, str(ROOT / self.SCRIPT), *args]
        return subprocess.run(command, capture_output=True, text=True, check=False, env=env)

    def test_the_default_level_writes_no_log(self) -> None:
        result = self.run(None, "version", "--requested", "1.2.3")
        assert result.returncode == 0
        assert result.stdout == "version=1.2.3\n"
        assert result.stderr == ""

    @pytest.mark.parametrize("level", ["DEBUG", "debug"])
    def test_the_debug_level_logs_to_stderr_and_leaves_stdout_alone(self, level: str) -> None:
        result = self.run(level, "version", "--requested", "1.2.3")
        assert result.stdout == "version=1.2.3\n"
        assert result.returncode == 0
        assert "DEBUG erp_ci.releases.commands.release_notes_command: Running ReleaseNotesCommand" in result.stderr

    def test_the_info_level_leaves_stdout_alone(self) -> None:
        assert self.run("INFO", "version", "--requested", "1.2.3").stdout == "version=1.2.3\n"

    def test_an_unknown_level_falls_back_to_warning_and_says_so(self) -> None:
        result = self.run("LOUD", "version", "--requested", "1.2.3")
        assert result.stdout == "version=1.2.3\n"
        assert result.stderr.splitlines() == [
            "WARNING erp_ci.releases.commands.release_notes_command: Unknown log level 'LOUD' in ERP_CI_LOG_LEVEL. "
            "Logging at WARNING instead."
        ]

    def test_an_error_of_the_script_ends_it_with_its_message_and_exit_code_1(self, tmp_path: Path) -> None:
        result = self.run(None, "write", "--version", "1.0.0", "--reports", str(tmp_path / "none"))
        assert result.returncode == 1
        assert result.stdout == ""
        assert result.stderr == (
            "ERROR erp_ci.releases.release_writer: No test report in none.\n"
            f"No test report in {tmp_path / 'none'}: a release never reaches master without its tests.\n"
        )

    def test_every_command_has_main_from_the_base_class(self) -> None:
        assert ROOT.resolve() == CiCommand.REPOSITORY
        assert getattr(CiCommand.handle, "__isabstractmethod__", False)
