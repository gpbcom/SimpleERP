from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.github.models.exceptions import SEGhCallFailed
from erp_ci.models.json_types import JsonTypes
from erp_ci.revisions.maintainer_comment.json_reader import JsonReader
from erp_ci.revisions.maintainer_comment.models.revision_target import RevisionTarget


class RevisionFinder:
    """Find the pull request of the agents that a ``/revise`` comment is about (UC-F25-13).

    Attributes:
        QUERY (str): The GraphQL query for the pull requests that close an issue.
        repo (str): The repository, ``owner/name``.
        agents_login (str): The login the agents' pull requests are opened by.
        gh (GhClient): The client of the ``gh`` command line.
        reader (JsonReader): The reader of the answers.
        logger (Logger): Logger instance.

    Notes:
        **A pull request from a fork is never revised**: the isolated runners run no job for a fork, so the answer
        is ``stuck`` with its problem.
    """

    QUERY: ClassVar[str] = (
        "query($owner: String!, $name: String!, $number: Int!) { repository(owner: $owner, name: $name) "
        "{ issue(number: $number) { closedByPullRequestsReferences(first: 20) { nodes { number state headRefName "
        "headRefOid headRepository { nameWithOwner } author { login } } } } } }"
    )

    def __init__(
        self, repo: str, agents_login: str, gh: Optional[GhClient] = None, logger: Optional[Logger] = None
    ) -> None:
        """Create the finder.

        Args:
            repo (str): The repository, ``owner/name``.
            agents_login (str): The login the agents' pull requests are opened by.
            gh (Optional[GhClient]): The client of ``gh``.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.agents_login = agents_login
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient(self.logger)
        self.reader = JsonReader()

    ############################
    # Internal Helpers Methods #
    ############################

    def _stuck(self, problem: str) -> RevisionTarget:
        """Return a target that says why the revision cannot start.

        Args:
            problem (str): The sentence that says why.

        Returns:
            RevisionTarget: A target with no pull request and this problem.
        """
        self.logger.info("The revision cannot start: %s", problem)
        return RevisionTarget("", "", "", problem)

    ############################
    # Publicly Exposed Methods #
    ############################

    def of_pull_request(self, number: int) -> RevisionTarget:
        """Read the pull request a comment was made on.

        Args:
            number (int): The number of the pull request.

        Returns:
            RevisionTarget: Its branch and head, or the problem.
        """
        try:
            data = json.loads(self.gh.output(["api", f"repos/{self.repo}/pulls/{number}"]))
        except (SEGhCallFailed, ValueError):
            return self._stuck(f"Pull request {number} could not be read from GitHub.")
        if self.reader.text(data, "head", "repo", "full_name") != self.repo:
            return self._stuck(f"Pull request {number} comes from a fork, and no job runs for a fork.")
        branch = self.reader.text(data, "head", "ref")
        sha = self.reader.text(data, "head", "sha")
        self.logger.debug("Pull request %d is on its branch at its head.", number)
        return RevisionTarget(str(number), branch, sha, "")

    def of_issue(self, number: int) -> RevisionTarget:
        """Find the one open pull request of the agents that closes an issue.

        Args:
            number (int): The number of the issue.

        Returns:
            RevisionTarget: Its branch and head, or the problem.
        """
        owner, _, name = self.repo.partition("/")
        args = ["api", "graphql", "-f", f"query={self.QUERY}", "-f", f"owner={owner}", "-f", f"name={name}"]
        try:
            data = json.loads(self.gh.output([*args, "-F", f"number={number}"]))
        except (SEGhCallFailed, ValueError):
            return self._stuck(f"The pull requests of issue {number} could not be read from GitHub.")
        nodes = self.reader.objects(data, "data", "repository", "issue", "closedByPullRequestsReferences", "nodes")
        found: List[JsonTypes.Object] = [
            node
            for node in nodes
            if self.reader.text(node, "author", "login") == self.agents_login
            and self.reader.text(node, "state") in ("", "OPEN")
        ]
        self.logger.debug("Issue %d has %d open pull requests of the agents.", number, len(found))
        if len(found) != 1:
            return self._stuck(
                f"Issue {number} needs exactly one open pull request of the agents, and it has {len(found)}."
            )
        node = found[0]
        if self.reader.text(node, "headRepository", "nameWithOwner") != self.repo:
            return self._stuck(f"The pull request of issue {number} comes from a fork, and no job runs for a fork.")
        return RevisionTarget(
            str(node.get("number")), self.reader.text(node, "headRefName"), self.reader.text(node, "headRefOid"), ""
        )
