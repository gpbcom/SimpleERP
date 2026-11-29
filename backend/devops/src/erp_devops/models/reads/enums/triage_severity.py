from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class TriageSeverity(StrEnum):
    """How severe a USER ticket is (BR-F25-14).

    Attributes:
        CRITICAL (str): The most severe tickets.
        HIGH (str): Severe tickets.
        NORMAL (str): The default severity.
        LOW (str): Minor tickets.
    """

    CRITICAL = "critical"
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"
