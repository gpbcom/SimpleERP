from __future__ import annotations

# First-party imports
from erp_devops.models.config.intake.exceptions.github_app_config.se_invalid_github_app_config_exception import (
    SEInvalidGithubAppConfigException,
)


class SEGithubAppConfigInvalidInstallationId(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``installation_id`` is provided."""
