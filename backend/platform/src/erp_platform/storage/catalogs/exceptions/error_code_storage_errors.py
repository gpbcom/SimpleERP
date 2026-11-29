from __future__ import annotations


class SEErrorCodeStorageError(Exception):
    """Base class for every error raised while storing the error codes."""


class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError):
    """Raised when the error code catalogue cannot be read or is invalid."""
