from __future__ import annotations


class SEConfigStorageError(Exception):
    """Base class for every error raised while reading a configuration file."""


class SEConfigFileUnreadableError(SEConfigStorageError):
    """Raised when a configuration file is missing, is not valid YAML or is not a mapping."""
