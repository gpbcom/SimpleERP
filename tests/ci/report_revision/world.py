from __future__ import annotations

# Standard library imports
import subprocess
from itertools import pairwise
from typing import List


class World:
    """The outcome of one run of ``report_revision.py`` against a stand-in GitHub, with every ``gh`` call it made."""

    def __init__(self, result: subprocess.CompletedProcess[str], calls: List[List[str]]):
        self.result = result
        self.calls = calls

    def fields(self, call: List[str], name: str) -> List[str]:
        prefix = f"{name}="
        return [
            value[len(prefix) :] for flag, value in pairwise(call) if flag in ("-f", "-F") and value.startswith(prefix)
        ]

    def posts_to(self, suffix: str) -> List[List[str]]:
        return [call for call in self.calls if len(call) > 1 and call[0] == "api" and call[1].endswith(suffix)]

    def comments(self) -> List[str]:
        return [body for call in self.posts_to("/comments") for body in self.fields(call, "body")]

    def comment_paths(self) -> List[str]:
        return [call[1] for call in self.posts_to("/comments")]

    def reviewers(self) -> List[str]:
        return [login for call in self.posts_to("/requested_reviewers") for login in self.fields(call, "reviewers[]")]

    def review_paths(self) -> List[str]:
        return [call[1] for call in self.posts_to("/requested_reviewers")]

    def writes(self) -> List[List[str]]:
        """Return the calls that write: any that carries a field or an explicit method."""
        return [call for call in self.calls if "-f" in call or "-F" in call or "-X" in call or "--method" in call]

    def others(self) -> List[List[str]]:
        """Return the writes that are neither the comment nor the review request."""
        return [call for call in self.writes() if not call[1].endswith(("/comments", "/requested_reviewers"))]
