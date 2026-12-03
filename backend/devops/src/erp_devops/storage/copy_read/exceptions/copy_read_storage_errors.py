from __future__ import annotations


class SECopyReadStorageError(Exception):
    """Base class for every error raised while recording or reading the reads of a copy."""


class SECopyReadUnreadableError(SECopyReadStorageError):
    """Raised when the record of reads cannot be written, or a file or line of it cannot be read."""
