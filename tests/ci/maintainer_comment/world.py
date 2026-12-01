from __future__ import annotations

# Standard library imports
import subprocess
from typing import Dict, List


class World:
    """The outcome of one run of ``maintainer_comment.py`` against a stand-in GitHub."""

    def __init__(self, result: subprocess.CompletedProcess[str], outputs: Dict[str, str], calls: List[List[str]]):
        self.result = result
        self.outputs = outputs
        self.calls = calls

    def permission_calls(self) -> List[List[str]]:
        return [call for call in self.calls if any("/permission" in part for part in call)]
