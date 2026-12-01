from __future__ import annotations


class SEInvalidTriageException(Exception):
    """Exception raised when an invalid Triage is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETriageAcknowledgeAfterResolve(SEInvalidTriageException):
    """Exception raised when ``acknowledge_by`` is after ``resolve_by``."""


class SETriageAmbiguousResolution(SEInvalidTriageException):
    """Exception raised when the resolution target is ambiguous."""


class SETriageInvalidAcknowledgeBy(SEInvalidTriageException):
    """Exception raised when an invalid ``acknowledge_by`` is provided."""


class SETriageInvalidPriority(SEInvalidTriageException):
    """Exception raised when an invalid ``priority`` is provided."""


class SETriageInvalidResolveAtNextRelease(SEInvalidTriageException):
    """Exception raised when an invalid ``resolve_at_next_release`` is provided."""


class SETriageInvalidResolveBy(SEInvalidTriageException):
    """Exception raised when an invalid ``resolve_by`` is provided."""


class SETriageInvalidSeverity(SEInvalidTriageException):
    """Exception raised when an invalid ``severity`` is provided."""


class SETriageInvalidStage(SEInvalidTriageException):
    """Exception raised when an invalid ``stage`` is provided."""


class SETriageInvalidState(SEInvalidTriageException):
    """Exception raised when an invalid ``state`` is provided."""


class SETriageInvalidTicket(SEInvalidTriageException):
    """Exception raised when an invalid ``ticket`` is provided."""


class SETriageInvalidTarget(SEInvalidTriageException):
    """Exception raised when an invalid ``target`` is provided."""


class SETriageInvalidTimeLeft(SEInvalidTriageException):
    """Exception raised when an invalid ``time_left`` is provided."""
