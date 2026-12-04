from __future__ import annotations


class SEBudgetRequestStorageError(Exception):
    """Base class for every error raised while storing a request budget."""


class SEBudgetRequestRecordUnreadableError(SEBudgetRequestStorageError):
    """Raised when a stored line is not a valid request budget."""
