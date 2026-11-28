from __future__ import annotations


class SEInvalidUserTicketException(Exception):
    """Exception raised when an invalid UserTicket is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
