from __future__ import annotations

# Standard library imports
import json
import os
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes


class ProductTicket:
    """The PRODUCT ticket of a fix, created in Backlog and linked to the USER feature (UC-F25-11, BR-F25-07).

    Attributes:
        ISSUE (str): The GraphQL query of a USER ticket's title and parent.
        LABEL (str): The family label of the ticket.
        APPROVAL_LABEL (str): The label that keeps the card in Backlog until a maintainer removes it.
        repo (str): The repository, ``owner/name``.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        - **It never removes a label, moves a project status, closes an issue or makes a sub-issue**: the D441 guard
          keeps the card in Backlog, and a USER feature holds exactly one ticket (D433).
        - The body names the issues without a closing keyword, so that merging the pull request closes none of them.
    """

    ISSUE: ClassVar[str] = (
        "query($owner:String!,$name:String!,$number:Int!){ repository(owner:$owner,name:$name){ "
        "issue(number:$number){ number title parent{ number } } } }"
    )
    LABEL: ClassVar[str] = "PRODUCT"
    APPROVAL_LABEL: ClassVar[str] = "needs-maintainer-approval"

    def __init__(self, repo: str, gh: Optional[GhClient] = None, logger: Optional[Logger] = None) -> None:
        """Initialise the creator for one repository.

        Args:
            repo (str): The repository, ``owner/name``.
            gh (Optional[GhClient]): The client of ``gh``. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient()
        self.repo = repo

    ############################
    # Internal Helpers Methods #
    ############################

    def _marker(self, branch: str) -> str:
        """Return the marker that identifies the ticket of a fix branch.

        Args:
            branch (str): The branch of the fix.

        Returns:
            str: The HTML comment written in the ticket's body.
        """
        return f"<!-- simpleerp-fix: {branch} -->"

    def _issue(self, issue: int) -> JsonTypes.Object:
        """Read a USER ticket's title and parent.

        Args:
            issue (int): The USER ticket.

        Returns:
            JsonTypes.Object: The issue as GitHub answers it.
        """
        owner, name = self.repo.split("/", 1)
        out = self.gh.output(
            [
                "api",
                "graphql",
                "-f",
                f"query={self.ISSUE}",
                "-f",
                f"owner={owner}",
                "-f",
                f"name={name}",
                "-F",
                f"number={issue}",
            ]
        )
        found = json.loads(out)["data"]["repository"]["issue"]
        assert isinstance(found, dict)
        self.logger.debug("Read the USER ticket #%d.", issue)
        return found

    def _find(self, branch: str) -> Optional[int]:
        """Find the open PRODUCT ticket of a fix branch by its marker.

        Args:
            branch (str): The branch of the fix.

        Returns:
            Optional[int]: The ticket's number, or ``None`` when there is none.
        """
        out = self.gh.output(
            [
                "issue",
                "list",
                "-R",
                self.repo,
                "--label",
                self.LABEL,
                "--state",
                "open",
                "--json",
                "number,body",
                "--limit",
                "200",
            ]
        )
        marker = self._marker(branch)
        for found in json.loads(out):
            if isinstance(found, dict) and marker in str(found.get("body") or ""):
                number = found["number"]
                assert isinstance(number, int)
                self.logger.debug("Found the PRODUCT ticket #%d.", number)
                return number
        self.logger.debug("No PRODUCT ticket marks the branch %s.", branch)
        return None

    def _body(self, branch: str, feature: int, issue: int, pull_request: int) -> str:
        """Write the body of the ticket, with no closing keyword.

        Args:
            branch (str): The branch of the fix.
            feature (int): The USER feature.
            issue (int): The USER ticket.
            pull_request (int): The pull request of the fix.

        Returns:
            str: The body.
        """
        return (
            f"{self._marker(branch)}\n\n"
            f"USER feature: #{feature}\n"
            f"USER ticket: #{issue}\n"
            f"Pull request: #{pull_request}\n\n"
            "This ticket stays in Backlog until a maintainer removes needs-maintainer-approval.\n"
        )

    def _with_body(self, body: str, args: List[str]) -> str:
        """Run ``gh`` with ``--body-file`` on a temporary file, removed whatever happens (TKT-27).

        Args:
            body (str): The text of the file.
            args (List[str]): The arguments of ``gh``, before ``--body-file``.

        Returns:
            str: The standard output of ``gh``.
        """
        handle, name = tempfile.mkstemp(suffix=".md")
        path = Path(name)
        try:
            with os.fdopen(handle, "w", encoding="utf-8") as stream:
                stream.write(body)
            self.logger.debug("Wrote the body to a temporary file.")
            return self.gh.output([*args, "--body-file", str(path)])
        finally:
            path.unlink(missing_ok=True)

    def _create(self, title: str, body: str) -> int:
        """Create the ticket with its two labels.

        Args:
            title (str): The title of the ticket.
            body (str): The body of the ticket.

        Returns:
            int: The number of the new ticket.
        """
        args = ["issue", "create", "-R", self.repo, "--title", title]
        args += ["--label", self.LABEL, "--label", self.APPROVAL_LABEL]
        out = self._with_body(body, args)
        number = int(out.strip().rstrip("/").rsplit("/", 1)[-1])
        self.logger.info("Created the PRODUCT ticket #%d.", number)
        return number

    def _comment_once(self, feature: int, ticket: int, pull_request: int) -> bool:
        """Comment on the USER feature, once per ticket.

        Args:
            feature (int): The USER feature.
            ticket (int): The PRODUCT ticket.
            pull_request (int): The pull request of the fix.

        Returns:
            bool: ``True`` when a comment was added, ``False`` when the feature already had it.
        """
        guard = f"<!-- simpleerp-product: {ticket} -->"
        listed = json.loads(self.gh.output(["api", f"repos/{self.repo}/issues/{feature}/comments"]))
        if any(isinstance(item, dict) and guard in str(item.get("body") or "") for item in listed):
            self.logger.debug("The feature #%d already names the ticket #%d.", feature, ticket)
            return False
        text = f"{guard}\nThe PRODUCT ticket #{ticket} follows the fix of pull request #{pull_request}.\n"
        self._with_body(text, ["issue", "comment", str(feature), "-R", self.repo])
        self.logger.info("Commented on the feature #%d.", feature)
        return True

    ############################
    # Publicly Exposed Methods #
    ############################

    def create(self, issue: int, pull_request: int, branch: str) -> Optional[int]:
        """Create, or reuse, the PRODUCT ticket of a fix and link it to the USER feature.

        Args:
            issue (int): The USER ticket.
            pull_request (int): The open pull request of the fix.
            branch (str): The branch of the fix.

        Returns:
            Optional[int]: The PRODUCT ticket, or ``None`` when the USER ticket has no parent feature, in which case
                nothing is created.
        """
        found = self._issue(issue)
        parent = found.get("parent")
        if not isinstance(parent, dict) or not isinstance(parent.get("number"), int):
            self.logger.warning("The USER ticket #%d has no parent feature.", issue)
            return None
        feature = parent["number"]
        assert isinstance(feature, int)
        ticket = self._find(branch)
        if ticket is None:
            body = self._body(branch, feature, issue, pull_request)
            ticket = self._create(f"GH-{issue}: {found.get('title')}", body)
        else:
            self.logger.info("Reusing the PRODUCT ticket #%d.", ticket)
        self._comment_once(feature, ticket, pull_request)
        return ticket
