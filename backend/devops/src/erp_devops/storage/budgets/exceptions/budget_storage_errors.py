from __future__ import annotations


class SEBudgetStorageError(Exception):
    """Base class for every error raised while storing a budget or a budget notice."""


class SEBudgetRecordUnreadableError(SEBudgetStorageError):
    """Raised when a stored line is not a valid budget or budget notice."""
