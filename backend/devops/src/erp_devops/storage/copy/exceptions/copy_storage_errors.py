from __future__ import annotations


class SECopyStorageError(Exception):
    """Base class for every error raised while storing or reading a masked copy."""


class SECopyStorageUnreadableError(SECopyStorageError):
    """Raised when a stored copy cannot be read or written, or is not a valid copy."""
