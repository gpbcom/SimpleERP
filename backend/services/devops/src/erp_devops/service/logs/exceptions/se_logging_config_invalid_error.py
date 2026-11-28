from __future__ import annotations

from erp_devops.service.logs.exceptions.se_logging_error import SELoggingError


class SELoggingConfigInvalidError(SELoggingError):
    """Raised when the logger file cannot be read or the logging module refuses it."""
