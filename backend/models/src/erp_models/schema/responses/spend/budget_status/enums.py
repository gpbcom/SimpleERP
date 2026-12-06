from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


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
