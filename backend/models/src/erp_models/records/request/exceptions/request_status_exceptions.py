from __future__ import annotations


class SEInvalidRequestStatusException(Exception):
    """Exception raised when an invalid RequestStatus is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestStatusInvalidRelease(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``release`` is provided."""


class SERequestStatusInvalidRequest(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestStatusInvalidStatus(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``status`` is provided."""


class SERequestStatusShippedWithoutRelease(SEInvalidRequestStatusException):
    """Exception raised when a shipped request has no ``release``."""
