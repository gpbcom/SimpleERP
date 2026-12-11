from __future__ import annotations


class SEInvalidBudgetSettingException(Exception):
    """Exception raised when an invalid BudgetSetting is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBudgetSettingInvalidAmountEur(SEInvalidBudgetSettingException):
    """Exception raised when an invalid ``amount_eur`` is provided."""
