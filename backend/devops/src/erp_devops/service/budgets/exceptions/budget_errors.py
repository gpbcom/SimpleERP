from __future__ import annotations


class SEBudgetError(Exception):
    """Base class for every error raised while following the budget of a request."""


class SEBudgetRequestUnknownError(SEBudgetError):
    """Raised when a budget is asked for something that is not a request number."""
