from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Change:
    """One commit of the release, with the pull request that brought it.

    Attributes:
        subject (str): The subject of the commit.
        kind (str): The group of the change: ``ticket``, ``harness``, ``specs``, ``ci`` or ``other``.
        pull_request (Optional[int]): The pull request that brought the commit, when its subject names one.
    """

    subject: str
    kind: str
    pull_request: Optional[int]
