from __future__ import annotations

# Standard library imports
import json
import subprocess
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Set, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes


class TriageLinks:
    """Write the triage of one request on GitHub: a duplicate link, a new voice, an unsure note, a proposal.

    Attributes:
        DUPLICATE (str): The decision for a request that repeats an open one.
        UNSURE (str): The decision for a request a maintainer must judge.
        FILED (str): The decision for a request that is new.
        DECISIONS (Set[str]): Every decision this script accepts.
        SEVERITIES (Set[str]): The severities of E-F25-11 a proposal may name.
        MARKER (str): The format of the hidden line that makes each comment write once.
        repo (str): The repository, ``owner/name``.
        logger (Logger): Logger instance.

    Notes:
        Reads the decision file that ``verdict.py`` wrote, ``{"issue": M, "decision": ..., "duplicate_of": N,
        "triage": {"severity": ..., "priority": ...}}``, and writes comments on M and N through ``gh``.
        ``TriageLinksCommand`` runs it as ``links.py --repo <owner/name> --decision <file>``.

        - **It never touches a label, ``needs-maintainer-approval`` included, and writes to M and N only.**
        - A comment carries a marker as its first line: a run again reads the comments and skips what is there.
        - Only fixed wording, issue numbers and the validated severity and priority reach GitHub, never model text.
        - The decision is fully validated before the first ``gh`` call.
    """

    DUPLICATE: ClassVar[str] = "duplicate"
    UNSURE: ClassVar[str] = "unsure"
    FILED: ClassVar[str] = "filed"
    DECISIONS: ClassVar[Set[str]] = {"duplicate", "unsure", "filed"}
    SEVERITIES: ClassVar[Set[str]] = {"critical", "high", "normal", "low"}
    MARKER: ClassVar[str] = "<!-- simpleerp-triage:{kind}:{number} -->"

    def __init__(self, repo: str, logger: Optional[Logger] = None) -> None:
        """Create the writer.

        Args:
            repo (str): The repository, ``owner/name``.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _is_number(self, value: JsonTypes.Value) -> bool:
        """Tell whether a value is an issue number: an ``int`` that is not a ``bool`` and is positive.

        Args:
            value (JsonTypes.Value): The value to test.

        Returns:
            bool: True when the value is a positive integer and not a ``bool``.
        """
        return isinstance(value, int) and not isinstance(value, bool) and value > 0

    def _validate(self, raw: JsonTypes.Value) -> Tuple[int, str, Optional[int], Optional[Tuple[str, str]]]:
        """Check the types of a decision and return its parts.

        Args:
            raw (JsonTypes.Value): The decoded decision file.

        Returns:
            Tuple[int, str, Optional[int], Optional[Tuple[str, str]]]: The request, the decision, the original
                and the severity and priority.

        Raises:
            ValueError: When the decision is malformed.
        """
        self.logger.debug("Validating a triage decision.")
        if not isinstance(raw, dict):
            self.logger.error("Invalid decision: it is not an object.")
            raise ValueError("The decision must be a JSON object.")
        for key in ("issue", "decision", "duplicate_of", "triage"):
            if key not in raw:
                self.logger.error("Invalid decision: it lacks a key.")
                raise ValueError(f"The decision lacks {key!r}.")
        number = raw["issue"]
        if not isinstance(number, int) or not self._is_number(number):
            self.logger.error("Invalid decision: it has no valid issue.")
            raise ValueError("Invalid issue: it must be a positive integer.")
        kind = raw["decision"]
        if not isinstance(kind, str) or kind not in self.DECISIONS:
            self.logger.error("Invalid decision: it has no valid decision.")
            raise ValueError("Invalid decision: it must be duplicate, unsure or filed.")
        original = raw["duplicate_of"]
        if original is not None and (not isinstance(original, int) or not self._is_number(original)):
            self.logger.error("Invalid decision: it has no valid duplicate_of.")
            raise ValueError("Invalid duplicate_of: it must be null or a positive integer.")
        if kind == self.DUPLICATE and original is None:
            self.logger.error("Invalid decision: it is a duplicate without an original.")
            raise ValueError("A duplicate must name the issue it repeats.")
        if original == number:
            self.logger.error("Invalid decision: it is a duplicate of itself.")
            raise ValueError("An issue cannot be a duplicate of itself.")
        triage = raw["triage"]
        proposal: Optional[Tuple[str, str]] = None
        if triage is not None:
            if not isinstance(triage, dict):
                self.logger.error("Invalid decision: it has an invalid triage.")
                raise ValueError("Invalid triage: it must be null or an object.")
            severity = triage.get("severity")
            priority = triage.get("priority")
            if not isinstance(severity, str) or severity not in self.SEVERITIES:
                self.logger.error("Invalid decision: it has an invalid severity.")
                raise ValueError("Invalid severity in triage.")
            if not self._is_number(priority):
                self.logger.error("Invalid decision: it has an invalid priority.")
                raise ValueError("Invalid priority in triage: it must be a positive integer.")
            proposal = (severity, str(priority))
        return number, kind, original, proposal

    def _marker(self, kind: str, number: int) -> str:
        """Return the hidden first line of a comment of ``kind`` about request ``number``.

        Args:
            kind (str): The kind of comment.
            number (int): The number of the request.

        Returns:
            str: The marker line.
        """
        return self.MARKER.format(kind=kind, number=number)

    def _gh(self, args: List[str]) -> str:
        """Run ``gh`` and return its standard output.

        Args:
            args (List[str]): The arguments of ``gh``, without the repository.

        Returns:
            str: The standard output of ``gh``.

        Raises:
            RuntimeError: When ``gh`` fails.
        """
        self.logger.debug("Running gh %s.", " ".join(args[:2]))
        result = subprocess.run(["gh", *args, "--repo", self.repo], capture_output=True, text=True, check=False)
        if result.returncode != 0:
            self.logger.error("gh %s failed with exit code %d.", " ".join(args[:2]), result.returncode)
            raise RuntimeError(f"gh {' '.join(args[:2])} failed: {result.stderr.strip()}")
        return result.stdout

    def _view(self, number: int) -> JsonTypes.Object:
        """Read the state and the comments of an issue.

        Args:
            number (int): The number of the issue.

        Returns:
            JsonTypes.Object: The state and the comments of the issue.
        """
        self.logger.debug("Viewing the issue #%d.", number)
        out = self._gh(["issue", "view", str(number), "--json", "state,comments"])
        return dict(json.loads(out))

    def _has_marker(self, view: JsonTypes.Object, marker: str) -> bool:
        """Tell whether a comment of the issue already starts with ``marker``.

        Args:
            view (JsonTypes.Object): The state and the comments of the issue.
            marker (str): The marker line to look for.

        Returns:
            bool: True when a comment starts with the marker.
        """
        self.logger.debug("Looking for the marker in the comments.")
        comments = view.get("comments")
        if not isinstance(comments, list):
            return False
        for comment in comments:
            body = comment.get("body") if isinstance(comment, dict) else None
            if isinstance(body, str) and body.splitlines()[:1] == [marker]:
                return True
        return False

    def _comment(self, number: int, view: JsonTypes.Object, marker: str, lines: List[str]) -> None:
        """Comment on an issue unless its ``marker`` is already there.

        Args:
            number (int): The number of the issue.
            view (JsonTypes.Object): The state and the comments of the issue.
            marker (str): The marker line of the comment.
            lines (List[str]): The lines of the comment, after the marker.
        """
        if self._has_marker(view, marker):
            self.logger.debug("Issue %d already carries %s.", number, marker)
            return
        self._gh(["issue", "comment", str(number), "--body", "\n".join([marker, *lines])])
        self.logger.info("Commented on issue %d.", number)

    def _duplicate(self, number: int, original: int, view: JsonTypes.Object) -> None:
        """Link a request to its original, add its voice there and close the request.

        Args:
            number (int): The number of the request.
            original (int): The number of the original issue.
            view (JsonTypes.Object): The state and the comments of the request.
        """
        self._comment(
            number,
            view,
            self._marker("duplicate", number),
            [f"Duplicate of #{original}", "", "This request is linked there as a new voice."],
        )
        origin = self._view(original)
        self._comment(
            original,
            origin,
            self._marker("voice", number),
            [f"A new voice: #{number} asks for the same and is closed as a duplicate of this issue."],
        )
        if view.get("state") == "OPEN":
            self._gh(["issue", "close", str(number), "--reason", "not planned"])
            self.logger.info("Closed issue %d as not planned.", number)

    def _unsure(self, number: int, original: Optional[int], view: JsonTypes.Object) -> None:
        """Say that a maintainer decides, and leave the request open.

        Args:
            number (int): The number of the request.
            original (Optional[int]): The number of the possible original, if any.
            view (JsonTypes.Object): The state and the comments of the request.
        """
        self.logger.debug("Commenting that the agents are unsure about #%d.", number)
        line = "The agents are unsure whether this request repeats an open one"
        line += f", possibly #{original}. " if original is not None else ". "
        self._comment(number, view, self._marker("unsure", number), [line + "A maintainer decides."])

    ############################
    # Publicly Exposed Methods #
    ############################

    def write(self, raw: JsonTypes.Value) -> None:
        """Validate a decision, then write what it asks for.

        Args:
            raw (JsonTypes.Value): The decoded decision file.

        Raises:
            ValueError: When the decision is malformed, before any write.
            RuntimeError: When a ``gh`` call fails.
        """
        self.logger.debug("Writing the links of a triage decision.")
        number, kind, original, proposal = self._validate(raw)
        view = self._view(number)
        if kind == self.DUPLICATE and original is not None:
            self._duplicate(number, original, view)
        elif kind == self.UNSURE:
            self._unsure(number, original, view)
        if proposal is not None:
            severity, priority = proposal
            self._comment(
                number,
                view,
                self._marker("proposal", number),
                [f"Proposed triage: severity {severity}, priority {priority}. A maintainer sets it."],
            )
