from __future__ import annotations


class SEInvalidEventEnvelopeException(Exception):
    """Exception raised when an invalid EventEnvelope is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEEventEnvelopeInvalidCompanyId(SEInvalidEventEnvelopeException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SEEventEnvelopeInvalidEventId(SEInvalidEventEnvelopeException):
    """Exception raised when an invalid ``event_id`` is provided."""


class SEEventEnvelopeInvalidEventType(SEInvalidEventEnvelopeException):
    """Exception raised when an invalid ``event_type`` is provided."""


class SEEventEnvelopeInvalidOccurredAt(SEInvalidEventEnvelopeException):
    """Exception raised when an invalid ``occurred_at`` is provided."""


class SEEventEnvelopeInvalidPayload(SEInvalidEventEnvelopeException):
    """Exception raised when an invalid ``payload`` is provided."""
