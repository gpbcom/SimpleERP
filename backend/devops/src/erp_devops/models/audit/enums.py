from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ActorRole(StrEnum):
    """The role of the person who changed or was refused a right (D452).

    Attributes:
        MAINTAINER (str): The repository maintainer (U47).
        HOSTING_ENGINEER (str): The hosting engineer (U48).
    """

    MAINTAINER = "maintainer"
    HOSTING_ENGINEER = "hosting_engineer"


@unique
class AuditDecision(StrEnum):
    """Whether the audited action was carried out.

    Attributes:
        ALLOWED (str): The action was carried out.
        REFUSED (str): The action was refused.
    """

    ALLOWED = "allowed"
    REFUSED = "refused"


@unique
class AuditKind(StrEnum):
    """What an audit entry records (BR-F25-11, UC-F25-17).

    Attributes:
        RUN_RECORDED (str): An agent run was recorded.
        READ (str): An agent read something.
        WRITE (str): An agent wrote something.
        RIGHT_CHANGED (str): A right of an agent was changed.
        RIGHT_REFUSED (str): A change of a right was refused.
    """

    RUN_RECORDED = "run_recorded"
    READ = "read"
    WRITE = "write"
    RIGHT_CHANGED = "right_changed"
    RIGHT_REFUSED = "right_refused"
