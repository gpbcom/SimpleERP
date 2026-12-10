from __future__ import annotations


class SEInvalidUserIdException(Exception):
    """Exception raised when an invalid UserId is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUserIdInvalidValue(SEInvalidUserIdException):
    """Exception raised when an invalid ``value`` is provided."""
