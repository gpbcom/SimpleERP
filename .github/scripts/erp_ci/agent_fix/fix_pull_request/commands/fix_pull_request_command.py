from __future__ import annotations

# Standard library imports
import argparse
import os
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agent_fix.fix_pull_request.fix_pull_request import FixPullRequest
from erp_ci.agent_fix.fix_pull_request.models.exceptions import SEFixRecordsRefused
from erp_ci.commands.ci_command import CiCommand


class FixPullRequestCommand(CiCommand):
    """The command ``fix_pull_request.py``: the fix branch and its draft pull request (UC-F25-10, BR-F25-05).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/agent_fix/fix_pull_request.py branch --repo <owner/name> --issue <n> --base develop
          python3 .github/scripts/agent_fix/fix_pull_request.py open --repo <owner/name> --issue <n> --branch <name>
            --base develop --red-record <file> --green-record <file> --run-url <url>
        - ``branch`` creates or reuses ``bugfix/GH-<n>-<slug>`` from the base. ``open`` opens the fix as
          a draft pull request to the base, or updates the one already open. It prints ``branch:
          <name>`` or ``pull-request: <n>`` and appends ``branch=`` or ``number=`` to
          ``$GITHUB_OUTPUT``. Records that do not prove the fix end it with exit code 2, before any
          write. It never merges, never marks ready and never labels.
    """

    DESCRIPTION: ClassVar[str] = "Create the fix branch of an issue and open its draft pull request (UC-F25-10)."

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _output(self, line: str) -> None:
        """Append a line to ``$GITHUB_OUTPUT`` when it is set.

        Args:
            line (str): The ``name=value`` line.
        """
        path = os.environ.get("GITHUB_OUTPUT")
        if path:
            with Path(path).open("a", encoding="utf-8") as file:
                file.write(f"{line}\n")
            self.logger.debug("Appended an output line.")
        else:
            self.logger.debug("GITHUB_OUTPUT is not set.")

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run ``branch`` or ``open``.

        Args:
            argv (List[str]): The subcommand and its options.

        Returns:
            int: 0 when done, 2 when the records are refused or the arguments are wrong.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        commands = parser.add_subparsers(dest="command", required=True)
        branch = commands.add_parser("branch")
        opening = commands.add_parser("open")
        for sub in (branch, opening):
            sub.add_argument("--repo", required=True)
            sub.add_argument("--issue", type=int, required=True)
            sub.add_argument("--base", required=True)
        opening.add_argument("--branch", required=True)
        opening.add_argument("--red-record", required=True, type=Path)
        opening.add_argument("--green-record", required=True, type=Path)
        opening.add_argument("--run-url", required=True)
        args = parser.parse_args(argv)
        self.logger.debug("Running the %s command for the issue %d.", args.command, args.issue)
        maker = FixPullRequest(args.repo)
        try:
            if args.command == "branch":
                name = maker.branch(args.issue, args.base)
                self.logger.info("Created or reused the branch %s.", name)
                print(f"branch: {name}")
                self._output(f"branch={name}")
            else:
                number = maker.open(
                    args.issue, args.branch, args.base, args.red_record, args.green_record, args.run_url
                )
                self.logger.info("Opened or updated the pull request %d.", number)
                print(f"pull-request: {number}")
                self._output(f"number={number}")
        except SEFixRecordsRefused as error:
            self.logger.error("The records are refused: %s.", type(error).__name__)
            print(str(error), file=sys.stderr)
            return 2
        return 0
