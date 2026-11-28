from __future__ import annotations

from erp_devops.service.config.exceptions.se_devops_config_error import SEDevopsConfigError


class SEDevopsConfigInvalidError(SEDevopsConfigError):
    """Raised when the configuration file cannot be read or does not validate."""
