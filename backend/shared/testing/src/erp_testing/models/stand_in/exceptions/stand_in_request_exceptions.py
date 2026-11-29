from __future__ import annotations


class SEInvalidStandInRequestException(Exception):
    """Exception raised when an invalid StandInRequest is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEStandInRequestInvalidBody(SEInvalidStandInRequestException):
    """Exception raised when an invalid ``body`` is provided."""


class SEStandInRequestInvalidHeaders(SEInvalidStandInRequestException):
    """Exception raised when an invalid ``headers`` is provided."""


class SEStandInRequestInvalidMethod(SEInvalidStandInRequestException):
    """Exception raised when an invalid ``method`` is provided."""


class SEStandInRequestInvalidPath(SEInvalidStandInRequestException):
    """Exception raised when an invalid ``path`` is provided."""
