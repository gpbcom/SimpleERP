from __future__ import annotations

# First-party imports
from erp_devops.models.config.intake.exceptions.intake_config.se_invalid_intake_config_exception import (
    SEInvalidIntakeConfigException,
)


class SEIntakeConfigInvalidHealthSectors(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``health_sectors`` is provided."""
