from __future__ import annotations


class SEBudgetNoticeStorageError(Exception):
    """Base class for every error raised while storing a budget notice."""


class SEBudgetNoticeRecordUnreadableError(SEBudgetNoticeStorageError):
    """Raised when a stored line is not a valid budget notice."""
