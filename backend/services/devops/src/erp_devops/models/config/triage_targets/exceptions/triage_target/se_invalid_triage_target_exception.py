from __future__ import annotations


class SEInvalidTriageTargetException(Exception):
    """Exception raised when an invalid TriageTarget is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
