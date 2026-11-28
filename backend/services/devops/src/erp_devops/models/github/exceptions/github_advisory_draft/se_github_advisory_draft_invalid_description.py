from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.github_advisory_draft.se_invalid_github_advisory_draft_exception import (
    SEInvalidGithubAdvisoryDraftException,
)


class SEGithubAdvisoryDraftInvalidDescription(SEInvalidGithubAdvisoryDraftException):
    """Exception raised when an invalid ``description`` is provided."""
