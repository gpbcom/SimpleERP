from __future__ import annotations


class SEInvalidUserTicketItemException(Exception):
    """Exception raised when an invalid UserTicketItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
