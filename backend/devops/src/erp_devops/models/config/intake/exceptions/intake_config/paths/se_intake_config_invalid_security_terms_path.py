from __future__ import annotations

# First-party imports
from erp_devops.models.config.intake.exceptions.intake_config.se_invalid_intake_config_exception import (
    SEInvalidIntakeConfigException,
)


class SEIntakeConfigInvalidSecurityTermsPath(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``security_terms_path`` is provided."""
