from __future__ import annotations


class SEInvalidIntakeFilingException(Exception):
    """Exception raised when an invalid IntakeFiling is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEIntakeFilingInvalidFeature(SEInvalidIntakeFilingException):
    """Exception raised when an invalid ``feature`` is provided."""


class SEIntakeFilingInvalidReporters(SEInvalidIntakeFilingException):
    """Exception raised when an invalid ``reporters`` is provided."""


class SEIntakeFilingInvalidTicket(SEInvalidIntakeFilingException):
    """Exception raised when an invalid ``ticket`` is provided."""
