from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class AdmissionDecision(StrEnum):
    """What the budget decides for an agent run (D398).

    Attributes:
        ALLOWED (str): The run may start.
        STOPPED (str): The run is stopped, because the budget is reached.
    """

    ALLOWED = "allowed"
    STOPPED = "stopped"
