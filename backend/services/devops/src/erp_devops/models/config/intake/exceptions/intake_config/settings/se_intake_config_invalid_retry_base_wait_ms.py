from __future__ import annotations

# First-party imports
from erp_devops.models.config.intake.exceptions.intake_config.se_invalid_intake_config_exception import (
    SEInvalidIntakeConfigException,
)


class SEIntakeConfigInvalidRetryBaseWaitMs(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``retry_base_wait_ms`` is provided."""
