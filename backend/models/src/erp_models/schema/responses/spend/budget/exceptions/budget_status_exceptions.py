from __future__ import annotations


class SEInvalidBudgetStatusException(Exception):
    """Exception raised when an invalid BudgetStatus is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBudgetStatusInvalidAmountEur(SEInvalidBudgetStatusException):
    """Exception raised when an invalid ``amount_eur`` is provided."""


class SEBudgetStatusInvalidRequestId(SEInvalidBudgetStatusException):
    """Exception raised when an invalid ``request_id`` is provided."""


class SEBudgetStatusInvalidSharePct(SEInvalidBudgetStatusException):
    """Exception raised when an invalid ``share_pct`` is provided."""


class SEBudgetStatusInvalidSpentEur(SEInvalidBudgetStatusException):
    """Exception raised when an invalid ``spent_eur`` is provided."""


class SEBudgetStatusInvalidState(SEInvalidBudgetStatusException):
    """Exception raised when an invalid ``state`` is provided."""


class SEBudgetStatusInvalidThresholdsReached(SEInvalidBudgetStatusException):
    """Exception raised when an invalid ``thresholds_reached`` is provided."""
