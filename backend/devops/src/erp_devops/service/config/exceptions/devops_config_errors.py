from __future__ import annotations


class SEDevopsConfigError(Exception):
    """Base class for every error raised while loading the configuration of the service."""


class SEDevopsConfigInvalidError(SEDevopsConfigError):
    """Raised when the configuration file cannot be read or does not validate."""
