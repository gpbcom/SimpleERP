from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class IntakeRoute(StrEnum):
    """Where an accepted submission is filed (UC-F25-01, UC-F25-02, BR-F25-13).

    Attributes:
        PUBLIC_ISSUE (str): A public GitHub issue, for an ordinary bug or feature.
        PRIVATE_ADVISORY (str): A private security advisory, for a security report.
        PERSON (str): A person reads it first, because it could hold health data.
    """

    PUBLIC_ISSUE = "public-issue"
    PRIVATE_ADVISORY = "private-advisory"
    PERSON = "person"
