from __future__ import annotations


class SERequestStatusStorageError(Exception):
    """Base class for every error raised while storing a request status or one of its records."""


class SERequestNoticeRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request notice."""


class SERequestStatusRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request status."""


class SERequestWebhookRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request webhook."""


class SERequestCommentRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request comment."""


class SERequestOfferChoiceRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request offer choice."""


class SERequestRatingRecordUnreadableError(SERequestStatusStorageError):
    """Raised when a stored line is not a valid request rating."""
