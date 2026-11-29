from __future__ import annotations


class SEInvalidPageFilterException(Exception):
    """Exception raised when an invalid PageFilter is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``, and the problem handler answers it as an invalid request.
    """
