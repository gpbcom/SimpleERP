from __future__ import annotations


class SEConfigurationError(Exception):
    """Base class for every error raised while loading the configuration of the service."""


class SEConfigurationInvalidError(SEConfigurationError):
    """Raised when the configuration file cannot be read or does not validate."""
