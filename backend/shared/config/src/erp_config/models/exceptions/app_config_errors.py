from __future__ import annotations


class SEAppConfigError(Exception):
    """Base class for every error raised while reading the application configuration."""


class SEAppConfigInvalidError(SEAppConfigError):
    """Raised when validation refuses the configuration data."""


class SEAppConfigMissingDefaultError(SEAppConfigError):
    """Raised when a field of the model is not written in the configuration file."""


class SEAppConfigUnknownOverrideError(SEAppConfigError):
    """Raised when an environment variable names a path the configuration file does not hold."""


class SEAppConfigUnreadableError(SEAppConfigError):
    """Raised when the configuration file is missing, is not YAML or is not a mapping."""
