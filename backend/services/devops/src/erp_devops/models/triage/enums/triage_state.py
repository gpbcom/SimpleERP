from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class TriageState(StrEnum):
    """Whether a triage meets its target time.

    Attributes:
        ON_TIME (str): The target time is met so far.
        LATE (str): The target time is exceeded.

    Notes:
        See E-F25-11 (``docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md``) and BR-F25-14.
    """

    ON_TIME = "on_time"
    LATE = "late"
