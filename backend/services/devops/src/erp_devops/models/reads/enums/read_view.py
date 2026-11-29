from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ReadView(StrEnum):
    """Which saved view of a list the caller asks for (S-F25-L01 to S-F25-L03).

    Attributes:
        ALL (str): Every row, in the order of the list.
        NEEDS_ATTENTION (str): The rows in the state open.
        RECENTLY_CHANGED (str): The rows changed last first.
    """

    ALL = "all"
    NEEDS_ATTENTION = "needs-attention"
    RECENTLY_CHANGED = "recently-changed"
