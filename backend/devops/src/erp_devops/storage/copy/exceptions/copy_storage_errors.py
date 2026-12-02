from __future__ import annotations


class SECopyStorageError(Exception):
    """Base class for every error raised while storing or reading a company copy."""


class SECompanySourceNotFoundError(SECopyStorageError):
    """Raised when a company has no source file to read."""


class SECopyStorageUnreadableError(SECopyStorageError):
    """Raised when a stored file or line cannot be read or is not a valid record."""
