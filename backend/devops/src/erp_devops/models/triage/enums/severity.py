from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class Severity(StrEnum):
    """How severe a triaged request is.

    Attributes:
        CRITICAL (str): The most severe requests.
        HIGH (str): Severe requests.
        NORMAL (str): Requests of usual severity.
        LOW (str): Minor requests.

    Notes:
        See E-F25-11 (``docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md``) and BR-F25-14.
    """

    CRITICAL = "critical"
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"
