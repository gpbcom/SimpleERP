from __future__ import annotations


class SEInvalidRequestIdException(Exception):
    """Exception raised when an invalid RequestId is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestIdInvalidValue(SEInvalidRequestIdException):
    """Exception raised when an invalid ``value`` is provided."""
