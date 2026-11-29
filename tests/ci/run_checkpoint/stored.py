from __future__ import annotations

# Standard library imports
import json
import subprocess
from typing import ClassVar, Dict, List, Optional, cast

# Third-party imports
from pydantic import JsonValue


class Stored:
    """What one run of ``run_checkpoint.py`` left: its result, the stand-in GitHub, the calls and the git state.

    Attributes:
        MARKER (str): The first line of a checkpoint comment, before the run id.
        result (CompletedProcess): The finished script.
        world (Dict[str, JsonValue]): The stand-in GitHub after the run.
        calls (List[List[str]]): Every gh call, in order.
        git_before (Dict[str, str]): The state of the checkout before the run.
        git_after (Dict[str, str]): The state of the checkout after the run.
    """

    MARKER: ClassVar[str] = "<!-- agent-run-checkpoint run="

    def __init__(
        self,
        result: subprocess.CompletedProcess[str],
        world: Dict[str, JsonValue],
        calls: List[List[str]],
        git_before: Dict[str, str],
        git_after: Dict[str, str],
    ) -> None:
        self.result = result
        self.world = world
        self.calls = calls
        self.git_before = git_before
        self.git_after = git_after

    @property
    def exit_code(self) -> int:
        return self.result.returncode

    @property
    def stderr(self) -> str:
        return self.result.stderr

    @property
    def comments(self) -> List[Dict[str, JsonValue]]:
        return cast(List[Dict[str, JsonValue]], self.world["comments"])

    @property
    def checkpoint_comments(self) -> List[Dict[str, JsonValue]]:
        return [c for c in self.comments if str(c["body"]).startswith(self.MARKER)]

    @property
    def writes(self) -> List[List[str]]:
        return [call for call in self.calls if "-X" in call]

    @property
    def posts(self) -> List[List[str]]:
        return [call for call in self.writes if "POST" in call]

    @property
    def patches(self) -> List[List[str]]:
        return [call for call in self.writes if "PATCH" in call]

    @property
    def git_untouched(self) -> bool:
        return self.git_before == self.git_after and self.git_after["status"] == ""

    def checkpoint(self, run: str) -> Optional[Dict[str, JsonValue]]:
        """Return the checkpoint stored for ``run``, or None when it has no comment."""
        for comment in self.checkpoint_comments:
            body = str(comment["body"])
            if body.splitlines()[0] == f"{self.MARKER}{run} -->":
                block = body.split("```json\n", 1)[1].split("```", 1)[0]
                return cast(Dict[str, JsonValue], json.loads(block))
        return None
