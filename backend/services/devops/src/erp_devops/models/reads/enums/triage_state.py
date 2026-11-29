from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class TriageState(StrEnum):
    """Whether the target times of a triage are kept (E-F25-11).

    Attributes:
        ON_TIME (str): The target times are kept.
        LATE (str): A target time is missed.
    """

    ON_TIME = "on_time"
    LATE = "late"
