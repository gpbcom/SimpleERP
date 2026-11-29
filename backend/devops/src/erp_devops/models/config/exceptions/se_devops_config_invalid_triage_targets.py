from __future__ import annotations

# First-party imports
from erp_devops.models.config.exceptions.se_invalid_devops_config_exception import SEInvalidDevopsConfigException


class SEDevopsConfigInvalidTriageTargets(SEInvalidDevopsConfigException):
    """Exception raised when an invalid ``triage_targets`` is provided."""
