from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class ReadTarget(StrEnum):
    """What an agent can read during a run (BR-F25-04, D435).

    Attributes:
        MASKED_COPY (str): A masked copy of a customer's data, behind its own right.
        REPOSITORY (str): The code of a repository.
        SPECS (str): The specifications.
    """

    MASKED_COPY = "masked_copy"
    REPOSITORY = "repository"
    SPECS = "specs"


@unique
class WorkKind(StrEnum):
    """The kind of work a request asks for (E-F25-01, UC-F25-19).

    Attributes:
        BUG (str): A bug report.
        FEATURE (str): A feature request.
    """

    BUG = "bug"
    FEATURE = "feature"


@unique
class WriteKind(StrEnum):
    """What an agent can write during a run (BR-F25-05).

    Attributes:
        BRANCH (str): A branch.
        COMMENT (str): A comment.
        ISSUE (str): An issue.
        PULL_REQUEST (str): A pull request.

    Notes:
        There is no merge kind, because an agent never merges or deploys.
    """

    BRANCH = "branch"
    COMMENT = "comment"
    ISSUE = "issue"
    PULL_REQUEST = "pull_request"
