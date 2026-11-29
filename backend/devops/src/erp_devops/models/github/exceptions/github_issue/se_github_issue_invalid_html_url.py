from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.github_issue.se_invalid_github_issue_exception import (
    SEInvalidGithubIssueException,
)


class SEGithubIssueInvalidHtmlUrl(SEInvalidGithubIssueException):
    """Exception raised when an invalid ``html_url`` is provided."""
