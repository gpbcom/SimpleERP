from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class TicketState(StrEnum):
    """The state of a USER ticket (E-F25-03).

    Attributes:
        OPEN (str): The ticket is open.
        LATE (str): The ticket missed its target time.
        FLAGGED (str): The ticket was flagged by a maintainer.
    """

    OPEN = "open"
    LATE = "late"
    FLAGGED = "flagged"
