from __future__ import annotations


class SEInvalidRequestStatusItemException(Exception):
    """Exception raised when an invalid RequestStatusItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestStatusItemInvalidChangedAt(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``changed_at`` is provided."""


class SERequestStatusItemInvalidKind(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``kind`` is provided."""


class SERequestStatusItemInvalidReason(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``reason`` is provided."""


class SERequestStatusItemInvalidReference(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``reference`` is provided."""


class SERequestStatusItemInvalidRelease(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``release`` is provided."""


class SERequestStatusItemInvalidRequest(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestStatusItemInvalidStatus(SEInvalidRequestStatusItemException):
    """Exception raised when an invalid ``status`` is provided."""
