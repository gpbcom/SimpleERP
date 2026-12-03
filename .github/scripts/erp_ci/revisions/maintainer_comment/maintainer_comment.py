from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import ClassVar, Optional, Pattern, Tuple

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.models.json_types import JsonTypes
from erp_ci.revisions.maintainer_comment.json_reader import JsonReader
from erp_ci.revisions.maintainer_comment.maintainer_gate import MaintainerGate
from erp_ci.revisions.maintainer_comment.models.comment_decision import CommentDecision
from erp_ci.revisions.maintainer_comment.models.revision_target import RevisionTarget
from erp_ci.revisions.maintainer_comment.revision_finder import RevisionFinder


class MaintainerComment:
    """Turn the comment of a maintainer on the agents' work into a decision (UC-F25-12, UC-F25-13, D434).

    Attributes:
        APPROVAL_LABEL (str): The label of an issue or pull request that waits for a maintainer.
        COMMAND (Pattern[str]): The first line of a comment that holds a command.
        agents_login (str): The login of the agents.
        gate (MaintainerGate): The check that the commenter is a maintainer.
        finder (RevisionFinder): The search of the pull request to revise.
        reader (JsonReader): The reader of the event.
        logger (Logger): Logger instance.

    Notes:
        - **The comment body is untrusted**: it is only parsed, never passed to a shell.
        - The order is the command, then the target, then the commenter: a comment that is no command costs no call
          to GitHub.
        - A comment that is not a command of a maintainer on the agents' work decides ``none``.
    """

    APPROVAL_LABEL: ClassVar[str] = "needs-maintainer-approval"
    COMMAND: ClassVar[Pattern[str]] = re.compile(r"^/(approve|refuse|revise)(?:\s+(.*))?$", re.IGNORECASE | re.DOTALL)

    def __init__(
        self, repo: str, agents_login: str, gh: Optional[GhClient] = None, logger: Optional[Logger] = None
    ) -> None:
        """Create the decider.

        Args:
            repo (str): The repository, ``owner/name``.
            agents_login (str): The login of the agents.
            gh (Optional[GhClient]): The client of ``gh``.
            logger (Optional[Logger]): Logger instance.
        """
        self.agents_login = agents_login
        self.logger = logger if logger else getLogger(__name__)
        client = gh if gh else GhClient(self.logger)
        self.gate = MaintainerGate(repo, client, self.logger)
        self.finder = RevisionFinder(repo, agents_login, client, self.logger)
        self.reader = JsonReader()

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse(self, body: str) -> Tuple[str, str]:
        """Split a comment into its command and the text after it.

        Args:
            body (str): The body of the comment.

        Returns:
            Tuple[str, str]: The command in lower case and the rest of the body, or two empty strings.
        """
        text = body.replace("\r\n", "\n").strip()
        first, _, rest = text.partition("\n")
        found = self.COMMAND.match(first.strip())
        if not found:
            self.logger.debug("The comment holds no command.")
            return "", ""
        remainder = f"{found.group(2) or ''}\n{rest}".strip()
        self.logger.debug("The comment holds the command %s.", found.group(1).lower())
        return found.group(1).lower(), remainder

    def _is_agents_work(self, event: JsonTypes.Value) -> bool:
        """Tell whether the commented issue or pull request is the agents' work.

        Args:
            event (JsonTypes.Value): The decoded ``issue_comment`` payload.

        Returns:
            bool: ``True`` when it carries the approval label or its author is the agents.
        """
        labels = [self.reader.text(label, "name") for label in self.reader.objects(event, "issue", "labels")]
        agents = self.APPROVAL_LABEL in labels or self.reader.text(event, "issue", "user", "login") == self.agents_login
        self.logger.debug("The issue is the agents' work: %s.", agents)
        return agents

    def _revision(self, base: CommentDecision, request: str, target: RevisionTarget) -> CommentDecision:
        """Complete a ``/revise`` decision with its target.

        Args:
            base (CommentDecision): The decision so far.
            request (str): What the maintainer asks to change.
            target (RevisionTarget): The pull request found, or its problem.

        Returns:
            CommentDecision: ``revise`` with its branch, or ``stuck`` with its problem.
        """
        fields = base.outputs()
        problem = target.problem if request else "A revision needs a request after the command."
        if problem:
            return CommentDecision(**{**fields, "decision": "stuck", "problem": problem})
        self.logger.info("A maintainer asked a revision of pull request %s.", target.pull_request)
        return CommentDecision(
            **{
                **fields,
                "request": request,
                "branch": target.branch,
                "pull_request": target.pull_request,
                "head_sha": target.head_sha,
            }
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def decide(self, event: JsonTypes.Value) -> CommentDecision:
        """Decide what an ``issue_comment`` event asks.

        Args:
            event (JsonTypes.Value): The decoded ``issue_comment`` payload.

        Returns:
            CommentDecision: The decision, ``none`` when the comment is no command of a maintainer on agents' work.
        """
        command, text = self._parse(self.reader.text(event, "comment", "body"))
        if not command or not self._is_agents_work(event):
            self.logger.debug("The comment holds no command on the agents' work.")
            return CommentDecision()
        login = self.reader.text(event, "comment", "user", "login")
        if not self.gate.is_maintainer(login, self.reader.text(event, "comment", "user", "type")):
            self.logger.info("The comment is not from a maintainer, so it decides nothing.")
            return CommentDecision()
        raw = self.reader.get(event, "issue", "number")
        number = raw if isinstance(raw, int) and not isinstance(raw, bool) else 0
        is_pull_request = self.reader.get(event, "issue", "pull_request") is not None
        base = CommentDecision(
            decision=command,
            number=str(number),
            kind="pull_request" if is_pull_request else "issue",
            maintainer=login,
            decided_at=self.reader.text(event, "comment", "created_at"),
            comment_url=self.reader.text(event, "comment", "html_url"),
        )
        if command != "revise":
            self.logger.info("A maintainer decided %s on number %d.", command, number)
            return CommentDecision(**{**base.outputs(), "reason": text})
        target = self.finder.of_pull_request(number) if is_pull_request else self.finder.of_issue(number)
        return self._revision(base, text, target)
