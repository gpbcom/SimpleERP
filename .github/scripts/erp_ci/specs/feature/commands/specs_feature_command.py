from __future__ import annotations

# Standard library imports
import argparse
import os
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.specs.feature.specs_feature_creator import SpecsFeatureCreator


class SpecsFeatureCommand(CiCommand):
    """The command ``specs_feature.py``: create the SPECS feature and its agent tickets once the spec PR is approved.

    Attributes:
        USAGE (str): The usage text printed by ``--help``.

    Notes:
        Usage:
            python3 .github/scripts/specs/specs_feature.py --repo <owner/name> --pr <number> --author <login>
                [--board <file>]

        Once a maintainer has approved the specification pull request ``feature/specs-<n>`` of a USER feature, this
        reads the agents' draft comment, creates the SPECS feature and one ticket per draft ticket, makes each ticket
        a sub-issue of the feature, puts every card it created in Backlog and links the feature from the USER feature
        (UC-F25-07, BR-F25-07, E-F25-15, E-F25-06, D434).

        The environment holds ``GH_TOKEN`` (the repository calls) and ``PROJECT_TOKEN`` (the board calls).

        **Every refusal ends the command with exit code 1 before anything is created.**
    """

    USAGE: ClassVar[str] = "specs_feature.py --repo <owner/name> --pr <number> --author <login> [--board <file>]"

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
        """Create the SPECS feature and its tickets.

        Args:
            argv (List[str]): The arguments of the command line, without the program name.

        Returns:
            int: 0 when the feature and its tickets exist.
        """
        self.logger.debug("Creating the feature from %d arguments.", len(argv))
        parser = argparse.ArgumentParser(prog="specs_feature.py", description=self.USAGE)
        parser.add_argument("--repo", required=True, help="The repository, owner/name.")
        parser.add_argument("--pr", required=True, type=int, help="The specifications pull request.")
        parser.add_argument("--author", required=True, help="The login that wrote the draft comment.")
        parser.add_argument("--board", default=".claude/github.json", help="The board file.")
        args = parser.parse_args(argv)
        print(
            SpecsFeatureCreator(args.repo, os.environ.get("PROJECT_TOKEN", ""), self.logger).create(
                args.pr, args.author, args.board
            )
        )
        return 0
