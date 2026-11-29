from __future__ import annotations


class SEIntakeRecordStorageError(Exception):
    """Base class for every error raised while storing an intake record."""


class SEIntakeRecordUnreadableError(SEIntakeRecordStorageError):
    """Raised when a stored intake record cannot be read or is not a valid record."""


class SEIntakeRecordUnwritableError(SEIntakeRecordStorageError):
    """Raised when an intake record cannot be written to its folder."""
