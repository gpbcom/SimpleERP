from __future__ import annotations


class SEAuditStorageError(Exception):
    """Base class for every error raised while storing an audit entry."""


class SEAuditRecordUnreadableError(SEAuditStorageError):
    """Raised when a stored audit line cannot be read or is not a valid audit entry."""
