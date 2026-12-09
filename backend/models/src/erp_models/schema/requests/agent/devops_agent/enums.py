from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class AgentPermission(StrEnum):
    """A permission of the agents on a repository (UC-F25-17, BR-F25-04, BR-F25-05, D435).

    Attributes:
        CONTENTS (str): The GitHub App permission to read and write the contents.
        DEPLOY (str): Deploying, always refused by the service.
        ISSUES (str): The GitHub App permission to read and write the issues.
        MASKED_COPY_READ (str): The right to read the masked copy of a screenshot (BR-F25-04).
        MERGE (str): Merging a pull request, always refused by the service.
        PULL_REQUESTS (str): The GitHub App permission to read and write the pull requests.
        REMOVE_APPROVAL_LABEL (str): Removing the approval label, always refused by the service.
        SET_READY (str): Setting a pull request ready, always refused by the service.

    Notes:
        **MERGE, DEPLOY, SET_READY and REMOVE_APPROVAL_LABEL can be asked for and are always refused by the
        service** (BR-F25-05). The model accepts them so that the refusal can be audited.
    """

    CONTENTS = "contents"
    DEPLOY = "deploy"
    ISSUES = "issues"
    MASKED_COPY_READ = "masked-copy-read"
    MERGE = "merge"
    PULL_REQUESTS = "pull_requests"
    REMOVE_APPROVAL_LABEL = "remove-approval-label"
    SET_READY = "set-ready"


@unique
class RightAction(StrEnum):
    """What a right change does.

    Attributes:
        GRANT (str): The permission is given to the agents.
        REVOKE (str): The permission is taken from the agents.
    """

    GRANT = "grant"
    REVOKE = "revoke"
