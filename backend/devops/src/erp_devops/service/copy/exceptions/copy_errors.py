from __future__ import annotations


class SECopyError(Exception):
    """Base class for every error raised while refreshing or reading a masked copy."""


class SECopyNotFoundError(SECopyError):
    """Raised when a run has no masked copy."""


class SECopyReadRefusedError(SECopyError):
    """Raised when a read of a masked copy is refused."""


class SECopyRefreshFailedError(SECopyError):
    """Raised when the copy of a company cannot be refreshed."""


class SECopyRunBoundToAnotherCompanyError(SECopyError):
    """Raised when a refresh names another company than the one the run's copy belongs to."""
