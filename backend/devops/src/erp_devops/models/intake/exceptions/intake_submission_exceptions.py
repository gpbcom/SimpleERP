from __future__ import annotations


class SEInvalidIntakeSubmissionException(Exception):
    """Exception raised when an invalid IntakeSubmission is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEIntakeSubmissionInvalidCompanySectors(SEInvalidIntakeSubmissionException):
    """Exception raised when an invalid ``company_sectors`` is provided."""


class SEIntakeSubmissionInvalidExamples(SEInvalidIntakeSubmissionException):
    """Exception raised when an invalid ``examples`` is provided."""


class SEIntakeSubmissionInvalidSecurity(SEInvalidIntakeSubmissionException):
    """Exception raised when an invalid ``security`` is provided."""


class SEIntakeSubmissionInvalidSubmissionId(SEInvalidIntakeSubmissionException):
    """Exception raised when an invalid ``submission_id`` is provided."""
