from __future__ import annotations


class SEInvalidAuditQueryException(Exception):
    """Exception raised when an invalid AuditQuery is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAuditQueryInvalidKind(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEAuditQueryInvalidLimit(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``limit`` is provided."""


class SEAuditQueryInvalidOffset(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``offset`` is provided."""


class SEAuditQueryInvalidRequest(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``request`` is provided."""


class SEAuditQueryInvalidRunId(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEAuditQueryInvalidSince(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``since`` is provided."""


class SEAuditQueryInvalidUntil(SEInvalidAuditQueryException):
    """Exception raised when an invalid ``until`` is provided."""
