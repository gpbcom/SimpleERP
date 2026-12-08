from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class GithubAdvisoryState(StrEnum):
    """The state a private advisory is moved to.

    Attributes:
        CLOSED (str): The advisory is closed.
        PUBLISHED (str): The advisory is published.
    """

    CLOSED = "closed"
    PUBLISHED = "published"
