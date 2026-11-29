from __future__ import annotations


class SEInvalidServiceHealthException(Exception):
    """Exception raised when an invalid ServiceHealth is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEServiceHealthInvalidStatus(SEInvalidServiceHealthException):
    """Exception raised when an invalid ``status`` is provided."""
