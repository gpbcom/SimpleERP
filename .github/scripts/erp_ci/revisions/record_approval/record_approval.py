from __future__ import annotations

# Standard library imports
import json
from dataclasses import asdict
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.revisions.record_approval.models.approval_record import ApprovalRecord


class RecordApproval:
    """Record a maintainer's approval or refusal as a comment, and close what was refused (E-F25-08, D434).

    Attributes:
        MARKER (str): The start of the hidden line that holds a record.
        ASK_MARKER (str): The start of the hidden line of a request for a reason.
        repo (str): The repository, ``owner/name``.
        number (int): The issue or the pull request.
        kind (str): ``issue`` or ``pull_request``.
        gh (GhClient): The client of ``gh``.
        logger (Logger): Logger instance.

    Notes:
        - **An approval only records**: the label, the status, any merge and any project are never touched (D434,
          BR-F25-05). The maintainer removes ``needs-maintainer-approval`` themself.
        - A refusal keeps the issue public: it is closed as not planned, never locked, deleted or transferred
          (BR-F25-17). A pull request is closed, never merged, and its branch is kept.
        - The reason is untrusted text: it reaches ``gh`` as one argument of a list, never through a shell.
    """

    MARKER: ClassVar[str] = "<!-- simpleerp-approval: "
    ASK_MARKER: ClassVar[str] = "<!-- simpleerp-approval-reason-request: "

    def __init__(
        self,
        repo: str,
        number: int,
        kind: str,
        gh: Optional[GhClient] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the recorder of one target.

        Args:
            repo (str): The repository, ``owner/name``.
            number (int): The issue or the pull request.
            kind (str): ``issue`` or ``pull_request``.
            gh (Optional[GhClient]): The client of ``gh``. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient()
        self.repo = repo
        self.number = number
        self.kind = kind

    ############################
    # Internal Helpers Methods #
    ############################

    def _bodies(self) -> List[str]:
        """Read the bodies of every comment of the target, across every page.

        Returns:
            List[str]: The bodies, oldest first.
        """
        out = self.gh.output(["api", f"repos/{self.repo}/issues/{self.number}/comments", "--paginate"])
        decoder = json.JSONDecoder()
        bodies: List[str] = []
        position = 0
        while position < len(out):
            if out[position].isspace():
                position += 1
                continue
            page, position = decoder.raw_decode(out, position)
            for comment in page:
                body = comment.get("body") if isinstance(comment, dict) else None
                if isinstance(body, str):
                    bodies.append(body)
        self.logger.debug("Read %d comments of #%d.", len(bodies), self.number)
        return bodies

    def _post(self, body: str) -> None:
        """Post one comment on the target.

        Args:
            body (str): The text of the comment.
        """
        self.gh.output(["api", f"repos/{self.repo}/issues/{self.number}/comments", "-f", f"body={body}", "--silent"])
        self.logger.info("Posted a comment on #%d.", self.number)

    def _close(self) -> None:
        """Close the target: an issue as not planned, a pull request unmerged."""
        if self.kind == "pull_request":
            args = ["api", "-X", "PATCH", f"repos/{self.repo}/pulls/{self.number}", "-f", "state=closed", "--silent"]
        else:
            args = [
                "api",
                "-X",
                "PATCH",
                f"repos/{self.repo}/issues/{self.number}",
                "-f",
                "state=closed",
                "-f",
                "state_reason=not_planned",
                "--silent",
            ]
        self.gh.output(args)
        self.logger.info("Closed #%d.", self.number)

    def _sentence(self, record: ApprovalRecord) -> str:
        """Write the sentence for people that goes above the hidden record.

        Args:
            record (ApprovalRecord): The decision.

        Returns:
            str: One sentence: who decided what, when and why.
        """
        why = "" if record.reason == "-" else f" Reason: {record.reason}"
        self.logger.debug("Wrote the sentence of the decision on #%d.", self.number)
        return f"@{record.maintainer} {record.decision} #{self.number} on {record.decided_at}.{why}"

    def _recorded(self, bodies: List[str], comment_url: str) -> bool:
        """Tell whether a record already names this comment.

        Args:
            bodies (List[str]): The bodies of the comments of the target.
            comment_url (str): The URL of the maintainer's comment.

        Returns:
            bool: ``True`` when a record names ``comment_url``.
        """
        for body in bodies:
            for line in body.splitlines():
                if not (line.startswith(self.MARKER) and line.endswith(" -->")):
                    continue
                try:
                    found = json.loads(line[len(self.MARKER) : -len(" -->")])
                except ValueError:
                    self.logger.warning("A record of #%d is not valid JSON.", self.number)
                    continue
                if isinstance(found, dict) and found.get("comment") == comment_url:
                    return True
        return False

    ############################
    # Publicly Exposed Methods #
    ############################

    def record(self, decision: str, maintainer: str, decided_at: str, comment_url: str, reason: str) -> str:
        """Record a decision, and close the target when it is a refusal.

        Args:
            decision (str): ``approve`` or ``refuse``.
            maintainer (str): The login of the maintainer.
            decided_at (str): When the maintainer decided.
            comment_url (str): The URL of the maintainer's comment.
            reason (str): The reason, possibly blank.

        Returns:
            str: ``recorded`` when a record was posted, ``duplicate`` when this comment was already handled, or
            ``reason-requested`` when a refusal had no reason.
        """
        clean = reason.strip()
        bodies = self._bodies()
        if decision == "refuse" and not clean:
            ask = f"{self.ASK_MARKER}{json.dumps({'comment': comment_url})} -->"
            if any(ask in body for body in bodies):
                self.logger.debug("The reason was already requested for %s.", comment_url)
                return "duplicate"
            self._post(f"@{maintainer} a refusal needs a reason. Please reply with the reason.\n{ask}")
            self.logger.warning("Refusal of #%d has no reason.", self.number)
            return "reason-requested"
        if self._recorded(bodies, comment_url):
            self.logger.debug("Comment %s is already recorded.", comment_url)
            return "duplicate"
        record = ApprovalRecord(
            ticket=f"#{self.number}",
            maintainer=maintainer,
            decision="approved" if decision == "approve" else "refused",
            reason=clean if clean else "-",
            decided_at=decided_at,
            comment=comment_url,
        )
        payload: Dict[str, str] = asdict(record)
        self._post(f"{self._sentence(record)}\n{self.MARKER}{json.dumps(payload)} -->")
        if record.decision == "refused":
            self._close()
        return "recorded"
