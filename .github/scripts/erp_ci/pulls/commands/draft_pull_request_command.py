from __future__ import annotations

# Standard library imports
import argparse
import sys
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.pulls.draft_pull_request import DraftPullRequest
from erp_ci.pulls.models.draft_options import DraftOptions


class DraftPullRequestCommand(CiCommand):
    """The command ``draft_pull_request.py``: open or update the draft pull request of a verified branch.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Check a verified candidate, render its body and open or update its draft pull request.

        Usage:
            python3 .github/scripts/draft_pull_request.py --repo <owner/name> --branch <branch> --base <base>
                --verification <file.json> --summary <file.json> --body-file <file.md>
                [--checkpoint <file.json>] [--frontend] [--screenshot <path> ...] [--template <file.md>]

        Exit codes: 0 with ``pull_request=<n>`` on stdout, 1 when the pull request is refused (the reasons are on
        stderr), 2 on a usage error.

        The pull request is refused unless the verification is ``Passed`` with the verdict ``PASS``, the remote head of
        the branch is the verified commit, the summary is complete and every check has an integer exit code. The body is
        written only to ``--body-file``, which must lie outside the checkout. The script only creates a draft, edits a
        pull request and removes the ``automerge`` label: it never merges, marks ready, reviews or adds a label
        (BR-F25-05). It uses the standard library only, as the runner's ``python3`` runs it.
    """

    DESCRIPTION: ClassVar[str] = "Open or update the draft pull request of a verified branch."

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _parser(self) -> argparse.ArgumentParser:
        """Build the command line.

        Returns:
            argparse.ArgumentParser: The parser.
        """
        self.logger.debug("Building the argument parser.")
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--branch", required=True)
        parser.add_argument("--base", required=True)
        parser.add_argument("--verification", required=True)
        parser.add_argument("--summary", required=True)
        parser.add_argument("--body-file", required=True)
        parser.add_argument("--checkpoint")
        parser.add_argument("--frontend", action="store_true")
        parser.add_argument("--screenshot", action="append")
        parser.add_argument("--template")
        return parser

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Open or update the draft pull request, and print its number or why it is refused.

        Args:
            argv (List[str]): The command line, without the program name.

        Returns:
            int: ``0`` when the pull request is open, ``1`` when it is refused.
        """
        self.logger.debug("Drafting a pull request from %d arguments.", len(argv))
        arguments = self._parser().parse_args(argv)
        options = DraftOptions(
            repo=str(arguments.repo),
            branch=str(arguments.branch),
            base=str(arguments.base),
            verification_file=str(arguments.verification),
            summary_file=str(arguments.summary),
            body_file=str(arguments.body_file),
            checkpoint_file=arguments.checkpoint,
            frontend=bool(arguments.frontend),
            screenshots=list(arguments.screenshot or []),
            template_file=arguments.template,
            repository=self.REPOSITORY,
        )
        outcome = DraftPullRequest(options).draft()
        if outcome.pull_request is None:
            for reason in outcome.reasons:
                print(f"Refused: {reason}", file=sys.stderr)
            return 1
        for warning in outcome.warnings:
            print(warning, file=sys.stderr)
        self.logger.info("Drafted the pull request %s.", outcome.pull_request)
        print(f"pull_request={outcome.pull_request}")
        return 0
