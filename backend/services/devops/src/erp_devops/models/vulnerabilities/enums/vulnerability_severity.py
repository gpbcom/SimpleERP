from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class VulnerabilitySeverity(StrEnum):
    """How severe a reported vulnerability is.

    Attributes:
        CRITICAL (str): The most severe vulnerabilities.
        HIGH (str): Severe vulnerabilities.
        MEDIUM (str): Moderate vulnerabilities.
        LOW (str): Minor vulnerabilities.
    """

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
