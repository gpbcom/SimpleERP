from __future__ import annotations


class SEInvalidRequestWebhookException(Exception):
    """Exception raised when an invalid RequestWebhook is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestWebhookInvalidCompany(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestWebhookInvalidEvent(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``event`` is provided."""


class SERequestWebhookInvalidOccurredAt(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``occurred_at`` is provided."""


class SERequestWebhookInvalidReason(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``reason`` is provided."""


class SERequestWebhookInvalidRelease(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``release`` is provided."""


class SERequestWebhookInvalidRequest(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestWebhookInvalidStatus(SEInvalidRequestWebhookException):
    """Exception raised when an invalid ``status`` is provided."""
