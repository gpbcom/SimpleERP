from __future__ import annotations


class SERequestIntakeRecordError(Exception):
    """Base class for every error raised about an intake record."""


class SERequestIntakeRecordStorageError(SERequestIntakeRecordError):
    """Base class for every error raised while storing an intake record."""


class SERequestIntakeRecordUnreadableError(SERequestIntakeRecordStorageError):
    """Raised when a stored intake record cannot be read or is not a valid record."""


class SERequestIntakeRecordUnwritableError(SERequestIntakeRecordStorageError):
    """Raised when an intake record cannot be written to its folder."""
