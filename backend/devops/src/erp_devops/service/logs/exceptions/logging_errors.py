from __future__ import annotations


class SELoggingError(Exception):
    """Base class for every error raised while configuring the logs of the service."""


class SELoggingConfigInvalidError(SELoggingError):
    """Raised when the logger file cannot be read or the logging module refuses it."""
