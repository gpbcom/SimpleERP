from __future__ import annotations


class SECompanySourceStorageError(Exception):
    """Base class for every error raised while reading the live data of a company."""


class SECompanySourceNotFoundError(SECompanySourceStorageError):
    """Raised when a company has no source file to read."""


class SECompanySourceUnreadableError(SECompanySourceStorageError):
    """Raised when a source file cannot be read or is not a JSON object."""
