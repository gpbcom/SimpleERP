from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class BudgetNoticeKind(StrEnum):
    """The kinds of notice raised on a budget (D398).

    Attributes:
        REACHED (str): The budget is reached and the work stops.
        WARNING (str): A warning threshold is crossed.
    """

    REACHED = "reached"
    WARNING = "warning"
