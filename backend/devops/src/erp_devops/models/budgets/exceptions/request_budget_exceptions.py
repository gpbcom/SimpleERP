from __future__ import annotations


class SEInvalidRequestBudgetException(Exception):
    """Exception raised when an invalid RequestBudget is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestBudgetInvalidAmountEur(SEInvalidRequestBudgetException):
    """Exception raised when an invalid ``amount_eur`` is provided."""


class SERequestBudgetInvalidRequest(SEInvalidRequestBudgetException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestBudgetInvalidSetAt(SEInvalidRequestBudgetException):
    """Exception raised when an invalid ``set_at`` is provided."""


class SERequestBudgetInvalidSetBy(SEInvalidRequestBudgetException):
    """Exception raised when an invalid ``set_by`` is provided."""
