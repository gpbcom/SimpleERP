from __future__ import annotations

# Standard library imports
import argparse
import json
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.agents.approval_guard import ApprovalGuard
from erp_ci.commands.ci_command import CiCommand


class ApprovalGuardCommand(CiCommand):
    """The command ``approval_guard.py``: report and revert what an event did to the approval label (D441).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        HARNESS_FILE (str): The file, relative to the repository, that names the owner of the board and its title.
        logger (Logger): Logger instance.

    Notes:
        The environment holds ``GH_TOKEN`` (the repository), ``PROJECT_TOKEN`` (the board) and
        ``GITHUB_STEP_SUMMARY`` (the report, when set). An empty ``PROJECT_TOKEN`` makes the guard exit 1.
    """

    DESCRIPTION: ClassVar[str] = (
        "Report and revert every removal of the approval label and every status move made while it is on (D441)."
    )
    HARNESS_FILE: ClassVar[str] = ".claude/harness.json"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Guard the approval label for one event.

        Args:
            argv (List[str]): ``--repo <owner/name> --event-name <name> --event-path <file>``.

        Returns:
            int: The exit code of the guard.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--event-name", required=True)
        parser.add_argument("--event-path", required=True)
        args = parser.parse_args(argv)
        raw = json.loads(Path(args.event_path).read_text(encoding="utf-8"))
        event: Dict[str, object] = raw if isinstance(raw, dict) else {}
        guard = ApprovalGuard(
            args.repo,
            os.environ.get("PROJECT_TOKEN", ""),
            self.REPOSITORY / self.HARNESS_FILE,
            print,
            os.environ.get("GITHUB_STEP_SUMMARY") or None,
        )
        return guard.guard(args.event_name, event)
