from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.installation_token.se_invalid_github_installation_token_exception import (
    SEInvalidGithubInstallationTokenException,
)


class SEGithubInstallationTokenInvalidToken(SEInvalidGithubInstallationTokenException):
    """Exception raised when an invalid ``token`` is provided."""
