from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class GithubEventAction(StrEnum):
    """What happened on GitHub to an issue or a release.

    Attributes:
        CLOSED (str): An issue was closed.
        LABELED (str): A label was added to an issue.
        MILESTONED (str): A milestone was set on an issue.
        OPENED (str): An issue was opened.
        PUBLISHED (str): A release was published.
    """

    CLOSED = "closed"
    LABELED = "labeled"
    MILESTONED = "milestoned"
    OPENED = "opened"
    PUBLISHED = "published"


@unique
class GithubStateReason(StrEnum):
    """Why GitHub closed an issue.

    Attributes:
        COMPLETED (str): The issue was done.
        NOT_PLANNED (str): The issue will not be done.
    """

    COMPLETED = "completed"
    NOT_PLANNED = "not-planned"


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
