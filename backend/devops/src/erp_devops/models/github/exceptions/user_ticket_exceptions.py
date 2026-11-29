from __future__ import annotations


class SEInvalidUserTicketException(Exception):
    """Exception raised when an invalid UserTicket is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUserTicketInvalidComponentLabel(SEInvalidUserTicketException):
    """Exception raised when an invalid ``component_label`` is provided."""


class SEUserTicketInvalidIssue(SEInvalidUserTicketException):
    """Exception raised when an invalid ``issue`` is provided."""


class SEUserTicketInvalidReporters(SEInvalidUserTicketException):
    """Exception raised when an invalid ``reporters`` is provided."""
