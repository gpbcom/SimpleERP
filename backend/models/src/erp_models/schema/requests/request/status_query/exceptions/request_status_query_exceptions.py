from __future__ import annotations


class SEInvalidRequestStatusQueryException(Exception):
    """Exception raised when an invalid RequestStatusQuery is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestStatusQueryInvalidCompany(SEInvalidRequestStatusQueryException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestStatusQueryInvalidCursor(SEInvalidRequestStatusQueryException):
    """Exception raised when an invalid ``cursor`` is provided."""


class SERequestStatusQueryInvalidLimit(SEInvalidRequestStatusQueryException):
    """Exception raised when an invalid ``limit`` is provided."""
