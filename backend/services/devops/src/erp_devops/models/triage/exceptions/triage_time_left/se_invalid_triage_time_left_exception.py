from __future__ import annotations


class SEInvalidTriageTimeLeftException(Exception):
    """Exception raised when an invalid TriageTimeLeft is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
