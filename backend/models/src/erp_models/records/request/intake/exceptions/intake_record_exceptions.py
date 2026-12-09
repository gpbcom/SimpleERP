from __future__ import annotations


class SEInvalidIntakeRecordException(Exception):
    """Exception raised when an invalid IntakeRecord is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEIntakeRecordInvalidAdvisoryId(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``advisory_id`` is provided."""


class SEIntakeRecordInvalidFeatureNumber(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``feature_number`` is provided."""


class SEIntakeRecordInvalidFiled(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``filed`` is provided."""


class SEIntakeRecordInvalidRoute(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``route`` is provided."""


class SEIntakeRecordInvalidSubIssueLinked(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``sub_issue_linked`` is provided."""


class SEIntakeRecordInvalidTicketId(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``ticket_id`` is provided."""


class SEIntakeRecordInvalidTicketNumber(SEInvalidIntakeRecordException):
    """Exception raised when an invalid ``ticket_number`` is provided."""
