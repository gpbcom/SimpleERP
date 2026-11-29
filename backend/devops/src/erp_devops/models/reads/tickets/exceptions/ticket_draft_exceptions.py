from __future__ import annotations


class SEInvalidTicketDraftException(Exception):
    """Exception raised when an invalid TicketDraft is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETicketDraftInvalidComponentLabel(SEInvalidTicketDraftException):
    """Exception raised when an invalid ``component_label`` is provided."""


class SETicketDraftInvalidLabels(SEInvalidTicketDraftException):
    """Exception raised when an invalid ``labels`` is provided."""


class SETicketDraftInvalidReference(SEInvalidTicketDraftException):
    """Exception raised when an invalid ``reference`` is provided."""


class SETicketDraftInvalidReporter(SEInvalidTicketDraftException):
    """Exception raised when an invalid ``reporter`` is provided."""
