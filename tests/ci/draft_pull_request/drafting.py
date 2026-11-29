from __future__ import annotations

# Standard library imports
import subprocess
from typing import List


class Drafting:
    """The outcome of one run of ``draft_pull_request.py`` against a stand-in GitHub.

    Attributes:
        result (CompletedProcess[str]): The finished process.
        calls (List[List[str]]): Every ``gh`` call, in order.
        bodies (List[str]): The content of each ``--body-file``, read when its call was made.
        sha (str): The commit the checkout stood on.
        status (str): ``git status --porcelain`` of the checkout after the run.
        head_after (str): The checkout's HEAD after the run.
    """

    def __init__(
        self,
        result: subprocess.CompletedProcess[str],
        calls: List[List[str]],
        bodies: List[str],
        sha: str,
        status: str,
        head_after: str,
    ) -> None:
        self.result = result
        self.calls = calls
        self.bodies = bodies
        self.sha = sha
        self.status = status
        self.head_after = head_after

    def verb(self, call: List[str]) -> str:
        return " ".join(call[:2])

    def verbs(self) -> List[str]:
        return [self.verb(call) for call in self.calls]

    def creates(self) -> List[List[str]]:
        return [call for call in self.calls if self.verb(call) == "pr create"]

    def edits(self) -> List[List[str]]:
        return [call for call in self.calls if self.verb(call) == "pr edit"]

    def writes(self) -> List[List[str]]:
        return self.creates() + self.edits()

    def body(self) -> str:
        return self.bodies[-1]

    def removed_labels(self) -> List[str]:
        return [call[call.index("--remove-label") + 1] for call in self.edits() if "--remove-label" in call]
