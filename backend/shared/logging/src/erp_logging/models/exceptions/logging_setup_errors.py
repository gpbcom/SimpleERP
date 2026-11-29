from __future__ import annotations


class SELoggingSetupError(Exception):
    """Base class for every error raised while setting up the logging."""


class SELoggingConfigInvalidError(SELoggingSetupError):
    """Raised when the logger configuration is refused.

    Notes:
        It covers a missing ``context`` filter, a blank service and a configuration that ``dictConfig`` refuses.
    """


class SELoggingConfigUnreadableError(SELoggingSetupError):
    """Raised when the logger configuration file cannot be read, is not YAML or is not a mapping."""
