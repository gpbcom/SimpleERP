from __future__ import annotations

# First-party imports
from erp_devops.models.config.intake.exceptions.intake_config.se_invalid_intake_config_exception import (
    SEInvalidIntakeConfigException,
)


class SEIntakeConfigInvalidHdsCertifiedModelPath(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``hds_certified_model_path`` is provided."""
