from __future__ import annotations


class SEInvalidUserTicketItemException(Exception):
    """Exception raised when an invalid UserTicketItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUserTicketItemInvalidComponentLabel(SEInvalidUserTicketItemException):
    """Exception raised when an invalid ``component_label`` is provided."""


class SEUserTicketItemInvalidIssue(SEInvalidUserTicketItemException):
    """Exception raised when an invalid ``issue`` is provided."""


class SEUserTicketItemInvalidReporters(SEInvalidUserTicketItemException):
    """Exception raised when an invalid ``reporters`` is provided."""


class SEUserTicketItemInvalidState(SEInvalidUserTicketItemException):
    """Exception raised when an invalid ``state`` is provided."""
