from __future__ import annotations


class SEInvalidBudgetVersionException(Exception):
    """Exception raised when an invalid BudgetVersion is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBudgetVersionInvalidAmountEur(SEInvalidBudgetVersionException):
    """Exception raised when an invalid ``amount_eur`` is provided."""


class SEBudgetVersionInvalidRequestId(SEInvalidBudgetVersionException):
    """Exception raised when an invalid ``request_id`` is provided."""


class SEBudgetVersionInvalidSetAt(SEInvalidBudgetVersionException):
    """Exception raised when an invalid ``set_at`` is provided."""


class SEBudgetVersionInvalidSetBy(SEInvalidBudgetVersionException):
    """Exception raised when an invalid ``set_by`` is provided."""
