from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient


class ReportRevision:
    """What a revision run tells the maintainer on GitHub, posted through ``gh``.

    Attributes:
        OUTCOMES (List[str]): The outcomes a run can report.
        repo (str): The repository, ``owner/name``.
        number (int): The pull request or issue the revision was asked on.
        maintainer (str): The login of the maintainer who asked for the revision.
        run_url (str): The address of the run, empty when unknown.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        **It never merges, approves, labels or closes anything** (BR-F25-05): its only writes are one comment and,
        for a revision that pushed commits, the request of the maintainer's review.
    """

    OUTCOMES: ClassVar[List[str]] = ["success", "failure", "stuck"]

    def __init__(
        self,
        repo: str,
        number: int,
        maintainer: str,
        run_url: str,
        gh: GhClient,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the reporter.

        Args:
            repo (str): The repository, ``owner/name``.
            number (int): The pull request or issue the revision was asked on.
            maintainer (str): The login of the maintainer.
            run_url (str): The address of the run, empty when unknown.
            gh (GhClient): The client of ``gh``.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.number = number
        self.maintainer = maintainer
        self.run_url = run_url
        self.gh = gh
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _head_of(self, pull_request: int) -> str:
        """Return the SHA of the head of a pull request.

        Args:
            pull_request (int): The pull request.

        Returns:
            str: The SHA of its head commit.
        """
        return self.gh.output(["api", f"repos/{self.repo}/pulls/{pull_request}", "--jq", ".head.sha"]).strip()

    def _comment(self, number: int, body: str) -> None:
        """Post one comment.

        Args:
            number (int): The pull request or issue.
            body (str): The text of the comment.
        """
        self.gh.output(["api", f"repos/{self.repo}/issues/{number}/comments", "-f", f"body={body}", "--silent"])
        self.logger.info("Commented on #%d.", number)

    def _announce(self, pull_request: int) -> str:
        """Announce the revision on the pull request and request the maintainer's review.

        Args:
            pull_request (int): The pull request.

        Returns:
            str: What was done.
        """
        body = (
            "The agents revised this pull request, and the checks run on the new commits. "
            f"It now waits for the review of @{self.maintainer}."
        )
        self._comment(pull_request, body)
        self.gh.output(
            [
                "api",
                f"repos/{self.repo}/pulls/{pull_request}/requested_reviewers",
                "-f",
                f"reviewers[]={self.maintainer}",
                "--silent",
            ]
        )
        self.logger.info("Requested the review of %s on #%d.", self.maintainer, pull_request)
        return f"Announced the revision on #{pull_request} and requested the review of @{self.maintainer}."

    def _send_back(self, problem: str) -> str:
        """Hand the matter back to the maintainer with one comment.

        Args:
            problem (str): What went wrong, empty when unknown.

        Returns:
            str: What was done.
        """
        body = f"@{self.maintainer} the agents could not make this revision, so the matter is yours."
        if problem:
            body += f" The problem: {problem}"
        if self.run_url:
            body += f" The run: {self.run_url}"
        self._comment(self.number, body)
        self.logger.info("Sent #%d back to %s.", self.number, self.maintainer)
        return f"Sent #{self.number} back to @{self.maintainer}."

    ############################
    # Publicly Exposed Methods #
    ############################

    def report(self, outcome: str, pull_request: Optional[int], head_before: str, problem: str) -> str:
        """Report the outcome of a revision run.

        Args:
            outcome (str): ``success``, ``failure`` or ``stuck``.
            pull_request (Optional[int]): The pull request that was revised, when there is one.
            head_before (str): The SHA of its head before the run, empty when unknown.
            problem (str): What went wrong, empty when unknown.

        Returns:
            str: What was done.

        Notes:
            A ``success`` whose head did not move, or that names no pull request, is treated as ``stuck``.
        """
        if outcome == "success" and pull_request is not None:
            head = self._head_of(pull_request)
            if head != head_before:
                return self._announce(pull_request)
            self.logger.warning("The head of #%d did not move.", pull_request)
        return self._send_back(problem)
