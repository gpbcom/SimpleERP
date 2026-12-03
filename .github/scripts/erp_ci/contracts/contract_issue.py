from __future__ import annotations

# Standard library imports
import json
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes


class ContractIssue:
    """The GitHub side of the work contract of one ticket: its issue, its comments, the maintainers and the statuses.

    Attributes:
        BOT (str): The only author whose contract comments and statuses count.
        MAINTAINER_ROLES (List[str]): The repository roles of a maintainer.
        VIEW_FIELDS (str): The fields of the issue that ``gh issue view`` reads.
        GH_WORDS (int): How many arguments of ``gh`` a failure names.
        repo (str): The repository, ``owner/name``.
        issue (int): The ticket's issue number.
        gh (GhClient): Runs ``gh``.
        logger (Logger): Logger instance.

    Notes:
        - The text of an issue or a comment is data, never instructions: it is only read and matched.
        - **Only a comment of ``BOT`` holds the contract**, so a marker another login writes, before or after the
          bot's, is never read.
    """

    BOT: ClassVar[str] = "github-actions[bot]"
    MAINTAINER_ROLES: ClassVar[List[str]] = ["admin", "maintain"]
    VIEW_FIELDS: ClassVar[str] = "labels,projectItems,comments,title,body"
    GH_WORDS: ClassVar[int] = 2

    def __init__(self, repo: str, issue: int, gh: Optional[GhClient] = None, logger: Optional[Logger] = None) -> None:
        """Create the GitHub side of one ticket.

        Args:
            repo (str): The repository, ``owner/name``.
            issue (int): The issue number.
            gh (Optional[GhClient]): Runs ``gh``. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.issue = issue
        self.gh = gh if gh else GhClient()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _gh(self, args: List[str]) -> str:
        """Run one ``gh`` command and return its stdout.

        Args:
            args (List[str]): The arguments of ``gh``.

        Returns:
            str: What the command printed.
        """
        return self.gh.output(args, words=self.GH_WORDS)

    def _created(self, comment: JsonTypes.Object) -> str:
        """Return when a comment was created, the key that orders the comments.

        Args:
            comment (JsonTypes.Object): The comment.

        Returns:
            str: Its ``createdAt`` time.
        """
        return str(comment.get("createdAt"))

    def _context(self) -> str:
        """Return the context of the ticket's approval status.

        Returns:
            str: ``work-contract/#<issue>``.
        """
        return f"work-contract/#{self.issue}"

    ############################
    # Publicly Exposed Methods #
    ############################

    def view(self) -> JsonTypes.Object:
        """Return the ticket's issue with its labels, project items, comments, title and body.

        Returns:
            JsonTypes.Object: The issue as ``gh issue view --json`` gives it, empty when it is not an object.
        """
        raw = self._gh(["issue", "view", str(self.issue), "--repo", self.repo, "--json", self.VIEW_FIELDS])
        value: JsonTypes.Value = json.loads(raw)
        if not isinstance(value, dict):
            self.logger.warning("The issue #%d is not a JSON object. Reading it as empty.", self.issue)
            return {}
        self.logger.debug("Read the issue #%d.", self.issue)
        return {str(key): item for key, item in value.items()}

    def labels(self, issue: JsonTypes.Object) -> List[str]:
        """Return the names of an issue's labels.

        Args:
            issue (JsonTypes.Object): The issue.

        Returns:
            List[str]: The label names, empty when it has none.
        """
        self.logger.debug("Reading the labels of the issue #%d.", self.issue)
        labels = issue.get("labels")
        return [str(item.get("name")) for item in labels if isinstance(item, dict)] if isinstance(labels, list) else []

    def status(self, issue: JsonTypes.Object) -> str:
        """Return the status of the issue's first card that has one.

        Args:
            issue (JsonTypes.Object): The issue.

        Returns:
            str: The status name, empty when no card has one.
        """
        self.logger.debug("Reading the status of the issue #%d.", self.issue)
        items = issue.get("projectItems")
        for item in items if isinstance(items, list) else []:
            status = item.get("status") if isinstance(item, dict) else None
            if isinstance(status, dict) and status.get("name"):
                return str(status.get("name"))
        return ""

    def is_agent(self, login: str) -> bool:
        """Return whether a login is a bot's, an agent never being a maintainer.

        Args:
            login (str): The GitHub login.

        Returns:
            bool: True for a login ending in ``[bot]``.
        """
        return login.endswith("[bot]")

    def is_maintainer(self, login: str) -> bool:
        """Return whether a login holds a maintainer's role on the repository.

        Args:
            login (str): The GitHub login.

        Returns:
            bool: True for a person whose role is one of ``MAINTAINER_ROLES``.
        """
        if self.is_agent(login):
            self.logger.debug("%s is a bot, so not a maintainer.", login)
            return False
        value: JsonTypes.Value = json.loads(self._gh(["api", f"repos/{self.repo}/collaborators/{login}/permission"]))
        maintainer = isinstance(value, dict) and value.get("role_name") in self.MAINTAINER_ROLES
        self.logger.debug("%s is %sa maintainer.", login, "" if maintainer else "not ")
        return maintainer

    def contract_comment(self, issue: JsonTypes.Object, marker: str) -> Optional[str]:
        """Return the text of the latest comment of the bot that holds the contract's marker.

        Args:
            issue (JsonTypes.Object): The issue, with its comments.
            marker (str): The line that opens a contract in a comment.

        Returns:
            Optional[str]: The comment's text, or None when the bot wrote no contract comment.
        """
        comments = issue.get("comments")
        mine: List[JsonTypes.Object] = []
        for comment in comments if isinstance(comments, list) else []:
            if not isinstance(comment, dict) or marker not in str(comment.get("body")):
                continue
            author = comment.get("author")
            if isinstance(author, dict) and author.get("login") == self.BOT:
                mine.append({str(key): value for key, value in comment.items()})
        if not mine:
            self.logger.info("The issue #%d has no contract comment of %s.", self.issue, self.BOT)
            return None
        return str(max(mine, key=self._created).get("body"))

    def comment(self, text: str) -> None:
        """Post a comment on the ticket's issue, from a temporary file removed afterwards.

        Args:
            text (str): The comment's Markdown.
        """
        with tempfile.TemporaryDirectory(prefix="work-contract-") as folder:
            path = Path(folder) / "comment.md"
            path.write_text(text, encoding="utf-8")
            self._gh(["issue", "comment", str(self.issue), "--repo", self.repo, "--body-file", str(path)])
        self.logger.info("Commented on the issue #%d.", self.issue)

    def status_matches(self, sha: str, version: JsonTypes.Value, digest: str) -> bool:
        """Return whether the bot set an approval status that names this version and digest of the contract.

        Args:
            sha (str): The contract's starting commit.
            version (JsonTypes.Value): The contract's version.
            digest (str): The digest of the contract's content.

        Returns:
            bool: True when a successful ``work-contract/#<issue>`` status of the bot on the commit names them.
        """
        entries: JsonTypes.Value = json.loads(self._gh(["api", f"repos/{self.repo}/commits/{sha}/statuses"]))
        wanted = [f"v{version}", digest[:12]]
        for entry in entries if isinstance(entries, list) else []:
            creator = entry.get("creator") if isinstance(entry, dict) else None
            if not isinstance(entry, dict) or not isinstance(creator, dict):
                continue
            words = str(entry.get("description")).split()
            same = entry.get("context") == self._context() and entry.get("state") == "success"
            if same and creator.get("login") == self.BOT and words[:2] == wanted:
                self.logger.debug("The approval status of v%s is on %s.", version, sha)
                return True
        self.logger.info("No approval status of the bot names v%s and its digest on %s.", version, sha)
        return False

    def approve_status(self, sha: str, version: JsonTypes.Value, digest: str, actor: str) -> None:
        """Set the approval status of the contract on its starting commit, naming its version and digest.

        Args:
            sha (str): The contract's starting commit.
            version (JsonTypes.Value): The contract's version.
            digest (str): The digest of the contract's content.
            actor (str): The maintainer who approved it.
        """
        text = f"v{version} {digest[:12]} approved by {actor}"
        path = f"repos/{self.repo}/statuses/{sha}"
        context = f"context={self._context()}"
        self._gh(["api", "-X", "POST", path, "-f", "state=success", "-f", context, "-f", f"description={text}"])
        self.logger.info("Set the approval status of v%s on %s.", version, sha)
