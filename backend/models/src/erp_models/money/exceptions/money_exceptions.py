from __future__ import annotations


class SEInvalidMoneyException(Exception):
    """Exception raised when an invalid Money is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMoneyCurrencyMismatch(SEInvalidMoneyException):
    """Exception raised when two amounts in different currencies are added."""


class SEMoneyInvalidAmount(SEInvalidMoneyException):
    """Exception raised when an invalid ``amount`` is provided."""


class SEMoneyInvalidCurrency(SEInvalidMoneyException):
    """Exception raised when an invalid ``currency`` is provided."""
