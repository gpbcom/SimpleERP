from __future__ import annotations


class SEInvalidUserTicketDetailException(Exception):
    """Exception raised when an invalid UserTicketDetail is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
