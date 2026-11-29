from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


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
