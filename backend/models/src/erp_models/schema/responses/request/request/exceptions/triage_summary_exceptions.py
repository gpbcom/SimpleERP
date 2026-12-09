from __future__ import annotations


class SEInvalidTriageSummaryException(Exception):
    """Exception raised when an invalid TriageSummary is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETriageSummaryInvalidPriority(SEInvalidTriageSummaryException):
    """Exception raised when an invalid ``priority`` is provided."""


class SETriageSummaryInvalidSeverity(SEInvalidTriageSummaryException):
    """Exception raised when an invalid ``severity`` is provided."""


class SETriageSummaryInvalidState(SEInvalidTriageSummaryException):
    """Exception raised when an invalid ``state`` is provided."""
