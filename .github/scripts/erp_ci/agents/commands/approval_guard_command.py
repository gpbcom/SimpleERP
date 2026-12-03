from __future__ import annotations

# Standard library imports
import argparse
import json
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agents.approval_guard import ApprovalGuard
from erp_ci.commands.ci_command import CiCommand
from erp_ci.models.json_types import JsonTypes


class ApprovalGuardCommand(CiCommand):
    """The command ``approval_guard.py``: report and revert what an event did to the approval label (D441).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        HARNESS_FILE (str): The file, relative to the repository, that names the owner of the board and its title.
        logger (Logger): Logger instance.

    Notes:
        Report and revert every removal of the approval label and every status move made while it is on (D441).

        Usage:
            python3 .github/scripts/agents/approval_guard.py --repo <owner/name> --event-name <name> --event-path <file>

        The event name is issues, repository_dispatch, schedule or workflow_dispatch. Environment: GH_TOKEN (the
        repository), PROJECT_TOKEN (the board), GITHUB_STEP_SUMMARY (the report, when set).

        While ``needs-maintainer-approval`` is on an issue (BR-F25-07), its card may only rest in ``📥 Backlog``. Only a
        maintainer (a ``User`` whose role is admin or maintain, D452) may remove the label. The guard answers four
        events:

        - ``issues`` ``unlabeled`` of the label, by someone else: the label is put back, a report is commented, and any
          card of the board outside Backlog goes back to it. A maintainer's removal writes nothing.
        - ``issues`` ``labeled`` with the label: any card outside Backlog goes back to it, and a report is commented.
        - ``repository_dispatch`` ``projects_v2_item``: a labelled open issue whose card left Backlog is moved back,
          whoever moved it, because Backlog is the only status allowed while the label is on.
        - ``schedule`` and ``workflow_dispatch``: the same check over every open labelled issue.

        An empty PROJECT_TOKEN skips the board calls, still puts the label back, prints an error naming it and exits 1.
        Running it again writes nothing twice.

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
        self.logger.debug("Reading the arguments of the approval guard.")
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--event-name", required=True)
        parser.add_argument("--event-path", required=True)
        args = parser.parse_args(argv)
        raw = json.loads(Path(args.event_path).read_text(encoding="utf-8"))
        event: JsonTypes.Object = raw if isinstance(raw, dict) else {}
        guard = ApprovalGuard(
            args.repo,
            os.environ.get("PROJECT_TOKEN", ""),
            self.REPOSITORY / self.HARNESS_FILE,
            print,
            os.environ.get("GITHUB_STEP_SUMMARY") or None,
        )
        return guard.guard(args.event_name, event)
