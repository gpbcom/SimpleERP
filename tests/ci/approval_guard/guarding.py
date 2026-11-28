from __future__ import annotations

# Standard library imports
import subprocess
from typing import Dict, List, cast

# Third-party imports
from pydantic import JsonValue


class Guarding:
    """The outcome of one run of ``approval_guard.py`` against a stand-in GitHub."""

    def __init__(
        self, result: subprocess.CompletedProcess[str], world: Dict[str, JsonValue], calls: List[Dict[str, JsonValue]]
    ):
        self.result = result
        self.world = world
        self.calls = calls

    def output(self) -> str:
        return self.result.stdout + self.result.stderr

    def text(self, call: Dict[str, JsonValue]) -> str:
        return " ".join(cast(List[str], call["argv"]))

    def token(self, call: Dict[str, JsonValue]) -> str:
        return str(call["token"])

    def permission_calls(self) -> List[Dict[str, JsonValue]]:
        return [call for call in self.calls if self.text(call).endswith("/permission")]

    def label_puts(self) -> List[Dict[str, JsonValue]]:
        return [call for call in self.calls if "-X POST" in self.text(call) and "/labels" in self.text(call)]

    def comment_calls(self) -> List[Dict[str, JsonValue]]:
        return [call for call in self.calls if "-X POST" in self.text(call) and "/comments" in self.text(call)]

    def comments(self) -> List[str]:
        bodies = [a for call in self.comment_calls() for a in cast(List[str], call["argv"]) if a.startswith("body=")]
        return [body[len("body=") :] for body in bodies]

    def moves(self) -> List[Dict[str, JsonValue]]:
        return [call for call in self.calls if "updateProjectV2ItemFieldValue" in self.text(call)]

    def writes(self) -> List[Dict[str, JsonValue]]:
        return [*self.label_puts(), *self.comment_calls(), *self.moves()]

    def status(self, card: str) -> str:
        return str(cast(Dict[str, Dict[str, JsonValue]], self.world["items"])[card]["status"])

    def labels(self, number: int) -> List[str]:
        issues = cast(Dict[str, Dict[str, List[str]]], self.world["issues"])
        return issues[str(number)]["labels"]
