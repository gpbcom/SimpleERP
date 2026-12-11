from __future__ import annotations


class SEInvalidRequestStatusException(Exception):
    """Exception raised when an invalid RequestStatus is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestStatusDeclinedWithoutReason(SEInvalidRequestStatusException):
    """Exception raised when a declined request has no ``reason``."""


class SERequestStatusInvalidChangedAt(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``changed_at`` is provided."""


class SERequestStatusInvalidReason(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``reason`` is provided."""


class SERequestStatusInvalidRelease(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``release`` is provided."""


class SERequestStatusInvalidRequest(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestStatusInvalidStatus(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``status`` is provided."""


class SERequestStatusInvalidTitle(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``title`` is provided."""


class SERequestStatusPlannedWithoutRelease(SEInvalidRequestStatusException):
    """Exception raised when a planned request has no ``release``."""


class SERequestStatusShippedWithoutRelease(SEInvalidRequestStatusException):
    """Exception raised when a shipped request has no ``release``."""
