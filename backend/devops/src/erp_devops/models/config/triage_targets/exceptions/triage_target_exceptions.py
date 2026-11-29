from __future__ import annotations


class SEInvalidTriageTargetException(Exception):
    """Exception raised when an invalid TriageTarget is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETriageTargetAcknowledgeAfterResolve(SEInvalidTriageTargetException):
    """Exception raised when a TriageTarget acknowledges later than it resolves."""


class SETriageTargetAmbiguousResolution(SEInvalidTriageTargetException):
    """Exception raised when a TriageTarget does not state exactly one resolution target."""


class SETriageTargetInvalidAcknowledgeWithinH(SEInvalidTriageTargetException):
    """Exception raised when an invalid ``acknowledge_within_h`` is provided."""


class SETriageTargetInvalidResolveAtNextRelease(SEInvalidTriageTargetException):
    """Exception raised when an invalid ``resolve_at_next_release`` is provided."""


class SETriageTargetInvalidResolveWithinH(SEInvalidTriageTargetException):
    """Exception raised when an invalid ``resolve_within_h`` is provided."""
