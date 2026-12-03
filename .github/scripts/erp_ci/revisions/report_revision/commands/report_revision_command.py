from __future__ import annotations

# Standard library imports
import argparse
import os
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.github.gh_client import GhClient
from erp_ci.revisions.report_revision.report_revision import ReportRevision


class ReportRevisionCommand(CiCommand):
    """The command ``report_revision.py``: leave a revised pull request for review, or send the matter back.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/revisions/report_revision.py --repo <owner/name> --number <number>
            --maintainer <login> --outcome success,failure or stuck [--pull-request <number>]
            [--head-before <sha>] [--problem <text>]
        - After a revision run (UC-F25-13), a ``success`` that moved the head of the pull request is
          announced on it and the maintainer's review is requested. A ``failure``, a ``stuck`` run, or a
          ``success`` whose head did not move gets one comment that hands the matter back to the
          maintainer. It never merges, approves, labels or closes anything (BR-F25-05), and exits non-
          zero only when ``gh`` fails to post.
        The run's address is built from ``GITHUB_SERVER_URL``, ``GITHUB_REPOSITORY`` and ``GITHUB_RUN_ID`` when all
        three are set.
    """

    DESCRIPTION: ClassVar[str] = (
        "Leave the revised pull request for the maintainer's review, or send the matter back (UC-F25-13)."
    )

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _run_url(self) -> str:
        """Return the address of the running workflow, or an empty string when the variables are not set.

        Returns:
            str: The address of the run.
        """
        server = os.environ.get("GITHUB_SERVER_URL", "")
        repository = os.environ.get("GITHUB_REPOSITORY", "")
        run = os.environ.get("GITHUB_RUN_ID", "")
        if server and repository and run:
            return f"{server}/{repository}/actions/runs/{run}"
        self.logger.debug("The address of the run is not known.")
        return ""

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Report the outcome of the revision on GitHub.

        Args:
            argv (List[str]): The options of the command.

        Returns:
            int: 0 once the report is posted.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--number", type=int, required=True)
        parser.add_argument("--maintainer", required=True)
        parser.add_argument("--outcome", required=True, choices=ReportRevision.OUTCOMES)
        parser.add_argument("--pull-request", type=int, default=None)
        parser.add_argument("--head-before", default="")
        parser.add_argument("--problem", default="")
        args = parser.parse_args(argv)
        self.logger.debug("Reporting the outcome %s of the revision of #%d.", args.outcome, args.number)
        reporter = ReportRevision(args.repo, args.number, args.maintainer, self._run_url(), GhClient())
        message = reporter.report(args.outcome, args.pull_request, args.head_before, args.problem)
        self.logger.info("Reported the outcome %s of the revision of #%d.", args.outcome, args.number)
        print(message)
        return 0
