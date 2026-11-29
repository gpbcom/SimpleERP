from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.github_advisory.se_invalid_github_advisory_exception import (
    SEInvalidGithubAdvisoryException,
)


class SEGithubAdvisoryInvalidHtmlUrl(SEInvalidGithubAdvisoryException):
    """Exception raised when an invalid ``html_url`` is provided."""
