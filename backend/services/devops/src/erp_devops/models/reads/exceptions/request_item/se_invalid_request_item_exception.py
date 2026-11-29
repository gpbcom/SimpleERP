from __future__ import annotations


class SEInvalidRequestItemException(Exception):
    """Exception raised when an invalid RequestItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
