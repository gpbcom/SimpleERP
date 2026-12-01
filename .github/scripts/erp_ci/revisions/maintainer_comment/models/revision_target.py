from __future__ import annotations

# Standard library imports
from typing import NamedTuple


class RevisionTarget(NamedTuple):
    """The pull request a ``/revise`` comment asks the agents to change, or why none can be found.

    Attributes:
        pull_request (str): The number of the pull request, empty when there is none.
        branch (str): The branch of its head, empty when there is none.
        head_sha (str): The commit its head is at, empty when there is none.
        problem (str): The sentence that says why the revision cannot start, empty when it can.
    """

    pull_request: str
    branch: str
    head_sha: str
    problem: str
