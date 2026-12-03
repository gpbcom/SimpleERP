from __future__ import annotations

# Standard library imports
import json
import secrets
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Set, Tuple, cast

# First-party imports
from erp_ci.models.json_types import JsonTypes


class TriagePrompt:
    """Write the triage prompt and the candidate numbers of one request.

    Attributes:
        LABELS (Tuple[str, ...]): The labels of the open USER tickets that are candidates.
        LIMIT (str): The most issues listed per label.
        repo (str): The ``owner/name`` repository.
        event (Path): The GitHub ``issues`` event of the request.
        template (Path): The versioned prompt template.
        prompt_out (Path): Where the prompt is written.
        candidates_out (Path): Where the candidate numbers are written.
        logger (Logger): Logger instance.

    Notes:
        - The template comes first, so that the stable part can be cached.
        - **Customer text is fenced as data with a fresh nonce, and any ``<<<`` or ``>>>`` in it is spaced out so
          that it cannot open or close a fence.**
    """

    LABELS: ClassVar[Tuple[str, ...]] = ("USER-FEATURE-REQUEST", "USER-REPORTED-BUG")
    LIMIT: ClassVar[str] = "200"

    def __init__(
        self,
        repo: str,
        event: Path,
        template: Path,
        prompt_out: Path,
        candidates_out: Path,
        logger: Optional[Logger] = None,
    ) -> None:
        """Keep the inputs and outputs.

        Args:
            repo (str): The ``owner/name`` repository.
            event (Path): The GitHub ``issues`` event.
            template (Path): The prompt template.
            prompt_out (Path): The prompt file to write.
            candidates_out (Path): The candidates file to write.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.event = event
        self.template = template
        self.prompt_out = prompt_out
        self.candidates_out = candidates_out
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _neutralise(self, text: Optional[str]) -> str:
        """Space out every fence delimiter of ``text``.

        Args:
            text (Optional[str]): Customer text, possibly missing.

        Returns:
            str: The text without ``<<<`` or ``>>>``.
        """
        return (text or "").replace("<<<", "< < <").replace(">>>", "> > >")

    def _fence(self, content: str) -> str:
        """Fence ``content`` as untrusted data, with its own nonce.

        Args:
            content (str): Text already neutralised.

        Returns:
            str: The fenced block.
        """
        self.logger.debug("Fencing the untrusted data.")
        nonce = secrets.token_hex(16)
        return f"<<<UNTRUSTED DATA {nonce} BEGIN>>>\n{content}\n<<<UNTRUSTED DATA {nonce} END>>>\n"

    def _list_open(self, label: str) -> List[JsonTypes.Object]:
        """List the open issues of one label with ``gh``.

        Args:
            label (str): The issue label.

        Returns:
            List[JsonTypes.Object]: The issues, with their number, title and body.

        Raises:
            SystemExit: When ``gh`` fails or prints something else than JSON.
        """
        self.logger.debug("Listing the open issues labelled %s.", label)
        command = [
            "gh", "issue", "list", "--repo", self.repo, "--label", label, "--state", "open",
            "--limit", self.LIMIT, "--json", "number,title,body",
        ]  # fmt: skip
        try:
            done = subprocess.run(command, capture_output=True, text=True, check=False)
        except OSError as error:
            self.logger.error("Cannot run gh: %s.", type(error).__name__)
            raise SystemExit(f"Cannot run gh: {type(error).__name__}.") from error
        if done.returncode != 0:
            self.logger.error("gh failed for label %s.", label)
            raise SystemExit(f"gh failed for label {label}: {done.stderr.strip() or 'no message'}")
        try:
            return cast(List[JsonTypes.Object], json.loads(done.stdout))
        except json.JSONDecodeError as error:
            self.logger.error("gh printed invalid JSON for label %s.", label)
            raise SystemExit(f"gh printed invalid JSON for label {label}.") from error

    def _candidates(self, number: int) -> List[JsonTypes.Object]:
        """Collect the open USER tickets of both labels, without the request.

        Args:
            number (int): The request's own number.

        Returns:
            List[JsonTypes.Object]: The candidates, sorted by number.
        """
        self.logger.debug("Collecting the candidates other than #%d.", number)
        seen: Set[int] = set()
        found: List[JsonTypes.Object] = []
        for label in self.LABELS:
            for issue in self._list_open(label):
                issue_number = cast(int, issue["number"])
                if issue_number != number and issue_number not in seen:
                    seen.add(issue_number)
                    found.append(issue)
        return sorted(found, key=lambda issue: cast(int, issue["number"]))

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(self) -> None:
        """Write the prompt file and the candidates file.

        Raises:
            SystemExit: When ``gh`` fails, so that no file is written.
        """
        self.logger.debug("Building the triage prompt of %s.", self.repo)
        issue = json.loads(self.event.read_text(encoding="utf-8"))["issue"]
        candidates = self._candidates(int(issue["number"]))
        parts = [self.template.read_text(encoding="utf-8")]
        if candidates:
            lines = [
                f"Candidate #{item['number']}:\n{self._neutralise(cast(str, item['title']))}\n"
                f"{self._neutralise(cast(Optional[str], item['body']))}"
                for item in candidates
            ]
            parts.append("\n" + self._fence("\n\n".join(lines)))
        request = f"Title: {self._neutralise(issue['title'])}\n{self._neutralise(issue['body'])}"
        parts.append("\n" + self._fence(request))
        self.prompt_out.write_text("".join(parts), encoding="utf-8")
        numbers = [cast(int, item["number"]) for item in candidates]
        self.candidates_out.write_text(json.dumps(numbers), encoding="utf-8")
