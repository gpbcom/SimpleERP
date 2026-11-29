from __future__ import annotations

# Standard library imports
import subprocess
from typing import Dict, List, cast

# Third-party imports
from pydantic import JsonValue


class Linking:
    """The outcome of one run of ``links.py`` against a stand-in GitHub."""

    def __init__(self, result: subprocess.CompletedProcess[str], world: Dict[str, JsonValue], calls: List[List[str]]):
        self.result = result
        self.world = world
        self.calls = calls

    def state(self, number: int) -> str:
        return str(cast(Dict[str, Dict[str, JsonValue]], self.world["issues"])[str(number)]["state"])

    def comments(self, number: int) -> List[str]:
        issue = cast(Dict[str, Dict[str, JsonValue]], self.world["issues"])[str(number)]
        return [str(comment["body"]) for comment in cast(List[Dict[str, JsonValue]], issue["comments"])]

    def writes(self) -> List[List[str]]:
        return [call for call in self.calls if call[:1] == ["issue"] and call[1] != "view"]

    def written_issues(self) -> List[str]:
        return sorted({call[2] for call in self.writes()})
