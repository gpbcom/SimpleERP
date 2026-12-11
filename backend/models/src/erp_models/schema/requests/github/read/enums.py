from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class FeatureState(StrEnum):
    """The state of a USER feature (E-F25-02).

    Attributes:
        ACTIVE (str): The feature is active, the only state of the entity.
    """

    ACTIVE = "active"


@unique
class ReadView(StrEnum):
    """Which saved view of a list the caller asks for (S-F25-L01 to S-F25-L03).

    Attributes:
        ALL (str): Every row, in the order of the list.
        NEEDS_ATTENTION (str): The rows in the state open.
        OPEN (str): The rows that are not finished.
        OPEN_COUNTED (str): The votes that are counted (S-F25-L14).
        RECENTLY_CHANGED (str): The rows changed last first.
    """

    ALL = "all"
    NEEDS_ATTENTION = "needs-attention"
    OPEN = "open"
    OPEN_COUNTED = "open-counted"
    RECENTLY_CHANGED = "recently-changed"


@unique
class TicketState(StrEnum):
    """The state of a USER ticket (E-F25-03).

    Attributes:
        OPEN (str): The ticket is open.
        LATE (str): The ticket missed its target time.
        FLAGGED (str): The ticket was flagged by a maintainer.
    """

    OPEN = "open"
    LATE = "late"
    FLAGGED = "flagged"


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


@unique
class TriageState(StrEnum):
    """Whether the target times of a triage are kept (E-F25-11).

    Attributes:
        ON_TIME (str): The target times are kept.
        LATE (str): A target time is missed.
    """

    ON_TIME = "on-time"
    LATE = "late"
