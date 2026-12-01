from __future__ import annotations


class SEInvalidAuditEntryException(Exception):
    """Exception raised when an invalid AuditEntry is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAuditEntryInvalidActor(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``actor`` is provided."""


class SEAuditEntryInvalidAt(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``at`` is provided."""


class SEAuditEntryInvalidDecision(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``decision`` is provided."""


class SEAuditEntryInvalidEntryId(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``entry_id`` is provided."""


class SEAuditEntryInvalidKind(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEAuditEntryInvalidRepository(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEAuditEntryInvalidRequest(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``request`` is provided."""


class SEAuditEntryInvalidRunId(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEAuditEntryInvalidSubject(SEInvalidAuditEntryException):
    """Exception raised when an invalid ``subject`` is provided."""
