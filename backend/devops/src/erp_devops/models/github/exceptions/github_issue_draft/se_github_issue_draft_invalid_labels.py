from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.github_issue_draft.se_invalid_github_issue_draft_exception import (
    SEInvalidGithubIssueDraftException,
)


class SEGithubIssueDraftInvalidLabels(SEInvalidGithubIssueDraftException):
    """Exception raised when an invalid ``labels`` is provided."""
