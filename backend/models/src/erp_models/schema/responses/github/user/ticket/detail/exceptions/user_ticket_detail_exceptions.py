from __future__ import annotations


class SEInvalidUserTicketDetailException(Exception):
    """Exception raised when an invalid UserTicketDetail is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUserTicketDetailFeatureMismatch(SEInvalidUserTicketDetailException):
    """Exception raised when the feature is not the one of the ticket."""


class SEUserTicketDetailInvalidComponentLabel(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``component_label`` is provided."""


class SEUserTicketDetailInvalidFeature(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``feature`` is provided."""


class SEUserTicketDetailInvalidIssue(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``issue`` is provided."""


class SEUserTicketDetailInvalidReporters(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``reporters`` is provided."""


class SEUserTicketDetailInvalidState(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``state`` is provided."""


class SEUserTicketDetailInvalidTriage(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``triage`` is provided."""
