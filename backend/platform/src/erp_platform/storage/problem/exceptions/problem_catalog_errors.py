from __future__ import annotations


class SEProblemCatalogError(Exception):
    """Base class for every error raised while storing the error codes."""


class SEProblemCatalogUnreadableError(SEProblemCatalogError):
    """Raised when the error code catalogue cannot be read or is invalid."""
