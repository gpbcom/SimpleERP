from __future__ import annotations


class SERequestBudgetStorageError(Exception):
    """Base class for every error raised while storing a request budget."""


class SERequestBudgetRecordUnreadableError(SERequestBudgetStorageError):
    """Raised when a stored line is not a valid request budget."""
