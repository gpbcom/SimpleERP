from __future__ import annotations


class SEInvalidTicketDraftException(Exception):
    """Exception raised when an invalid TicketDraft is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
