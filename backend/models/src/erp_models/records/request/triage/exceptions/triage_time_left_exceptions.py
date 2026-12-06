from __future__ import annotations


class SEInvalidTriageTimeLeftException(Exception):
    """Exception raised when an invalid TriageTimeLeft is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETriageTimeLeftInvalidAcknowledgeLeftS(SEInvalidTriageTimeLeftException):
    """Exception raised when an invalid ``acknowledge_left_s`` is provided."""


class SETriageTimeLeftInvalidResolveLeftS(SEInvalidTriageTimeLeftException):
    """Exception raised when an invalid ``resolve_left_s`` is provided."""
