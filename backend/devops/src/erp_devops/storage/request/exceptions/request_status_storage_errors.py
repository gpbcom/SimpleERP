from __future__ import annotations


class SERequestStatusStorageError(Exception):
    """Base class for every error raised while storing a request status, notice or webhook."""


class SERequestNoticeRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request notice."""


class SERequestStatusRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request status."""


class SERequestWebhookRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request webhook."""
