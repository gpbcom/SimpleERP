from __future__ import annotations


class SEInvalidIntakeReceiptException(Exception):
    """Exception raised when an invalid IntakeReceipt is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEIntakeReceiptInvalidReference(SEInvalidIntakeReceiptException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEIntakeReceiptInvalidStatus(SEInvalidIntakeReceiptException):
    """Exception raised when an invalid ``status`` is provided."""
