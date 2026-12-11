from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class VoteState(StrEnum):
    """Whether a vote still counts (E-F25-14).

    Attributes:
        COUNTED (str): The vote counts.
        WITHDRAWN (str): The vote is withdrawn.
    """

    COUNTED = "counted"
    WITHDRAWN = "withdrawn"
