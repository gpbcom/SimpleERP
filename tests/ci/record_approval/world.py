from __future__ import annotations

# Standard library imports
import json
import re
import subprocess
from typing import ClassVar, Dict, List, cast

# Third-party imports
from pydantic import JsonValue


class ApprovalRun:
    """The outcome of one run of ``record_approval.py`` against a stand-in GitHub."""

    MARKER: ClassVar[re.Pattern[str]] = re.compile(r"^<!-- simpleerp-approval: (\{.*\}) -->$", re.MULTILINE)

    def __init__(self, result: subprocess.CompletedProcess[str], world: Dict[str, JsonValue], calls: List[List[str]]):
        self.result = result
        self.world = world
        self.calls = calls

    def item(self, number: int) -> Dict[str, JsonValue]:
        return cast(Dict[str, Dict[str, JsonValue]], self.world["items"])[str(number)]

    def state(self, number: int) -> str:
        return str(self.item(number)["state"])

    def bodies(self, number: int) -> List[str]:
        comments = cast(List[Dict[str, str]], self.item(number)["comments"])
        return [comment["body"] for comment in comments]

    def posted(self) -> List[str]:
        """Return the bodies this run posted, in order."""
        bodies: List[str] = []
        for call in self.calls:
            if "PATCH" not in call and "DELETE" not in call:
                bodies.extend(arg[len("body=") :] for arg in call if arg.startswith("body="))
        return bodies

    def records(self) -> List[Dict[str, str]]:
        """Return the JSON of every hidden marker this run posted."""
        found: List[Dict[str, str]] = []
        for body in self.posted():
            found.extend(json.loads(match) for match in self.MARKER.findall(body))
        return found

    def patches(self) -> List[List[str]]:
        return [call for call in self.calls if "PATCH" in call]

    def closing_patches(self) -> List[List[str]]:
        return [call for call in self.patches() if "state=closed" in call]

    def writes(self) -> List[List[str]]:
        """Return every call that is not a read of the comments."""
        return [call for call in self.calls if not (call[0] == "api" and "--paginate" in call)]

    def commands(self) -> str:
        """Return every call as one text, without the bodies of the comments, which are prose."""
        return " ".join(" ".join(arg for arg in call if not arg.startswith("body=")) for call in self.calls)
