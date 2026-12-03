from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.specs.pull_request.spec_pull_request import SpecPullRequest


class SpecPullRequestCommand(CiCommand):
    """The command ``spec_pull_request.py``: open the pull request of the agents' spec branch to ``develop``.

    Attributes:
        USAGE (str): The usage text printed by ``--help``.

    Notes:
        Usage:
            python3 .github/scripts/specs/spec_pull_request.py --repo <owner/name> --issue <number> --branch <branch>

        Prints ``pull_request=<n>`` (and appends it to ``$GITHUB_OUTPUT`` when it is set) once the pull request is open
        (UC-F25-06, BR-F25-05, E-F25-05, D435).

        **A refused branch or a failed call ends the command with exit code 1 and its reason on stderr.**
    """

    USAGE: ClassVar[str] = "spec_pull_request.py --repo <owner/name> --issue <number> --branch <branch>"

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
        """Open the spec pull request, or reuse the open one.

        Args:
            argv (List[str]): The arguments of the command line, without the program name.

        Returns:
            int: 0 when the pull request is open.
        """
        self.logger.debug("Opening the pull request from %d arguments.", len(argv))
        parser = argparse.ArgumentParser(prog="spec_pull_request.py", description=self.USAGE)
        parser.add_argument("--repo", required=True, help="The repository, owner/name.")
        parser.add_argument("--issue", required=True, type=int, help="The number of the USER feature.")
        parser.add_argument("--branch", required=True, help="The spec branch, feature/specs-<issue>.")
        args = parser.parse_args(argv)
        step = SpecPullRequest(args.repo, args.issue, args.branch, self.logger)
        number = step.open()
        print(f"pull_request={number}")
        step.publish(number)
        return 0
