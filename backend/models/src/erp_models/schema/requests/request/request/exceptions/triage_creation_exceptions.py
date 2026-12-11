from __future__ import annotations


class SEInvalidTriageCreationException(Exception):
    """Exception raised when an invalid TriageCreation is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETriageCreationInvalidPriority(SEInvalidTriageCreationException):
    """Exception raised when an invalid ``priority`` is provided."""


class SETriageCreationInvalidSeverity(SEInvalidTriageCreationException):
    """Exception raised when an invalid ``severity`` is provided."""


class SETriageCreationInvalidTicket(SEInvalidTriageCreationException):
    """Exception raised when an invalid ``ticket`` is provided."""
