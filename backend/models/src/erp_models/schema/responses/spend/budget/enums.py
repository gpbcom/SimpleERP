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


@unique
class BudgetState(StrEnum):
    """Where a request stands against its budget (D398).

    Attributes:
        REACHED (str): The budget is reached.
        WARNED (str): A warning threshold is crossed.
        WITHIN (str): The spend is below every warning threshold.
    """

    REACHED = "reached"
    WARNED = "warned"
    WITHIN = "within"
