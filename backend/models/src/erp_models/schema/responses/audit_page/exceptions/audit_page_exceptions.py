from __future__ import annotations


class SEInvalidAuditPageException(Exception):
    """Exception raised when an invalid AuditPage is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAuditPageInvalidEntries(SEInvalidAuditPageException):
    """Exception raised when an invalid ``entries`` is provided."""


class SEAuditPageInvalidLimit(SEInvalidAuditPageException):
    """Exception raised when an invalid ``limit`` is provided."""


class SEAuditPageInvalidOffset(SEInvalidAuditPageException):
    """Exception raised when an invalid ``offset`` is provided."""


class SEAuditPageInvalidTotal(SEInvalidAuditPageException):
    """Exception raised when an invalid ``total`` is provided."""
