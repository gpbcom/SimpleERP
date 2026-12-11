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


@unique
class TriageStage(StrEnum):
    """The stage a triage has reached.

    Attributes:
        TRIAGED (str): The request has been triaged.
        ACKNOWLEDGED (str): The triage has been acknowledged.
        RESOLVED (str): The request has been resolved.

    Notes:
        See E-F25-11 (``docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md``) and BR-F25-14.
    """

    TRIAGED = "triaged"
    ACKNOWLEDGED = "acknowledged"
    RESOLVED = "resolved"


@unique
class TriageState(StrEnum):
    """Whether a triage meets its target time.

    Attributes:
        ON_TIME (str): The target time is met so far.
        LATE (str): The target time is exceeded.

    Notes:
        See E-F25-11 (``docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md``) and BR-F25-14.
    """

    ON_TIME = "on-time"
    LATE = "late"
