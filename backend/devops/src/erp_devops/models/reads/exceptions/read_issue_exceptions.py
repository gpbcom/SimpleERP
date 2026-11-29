from __future__ import annotations


class SEInvalidReadIssueException(Exception):
    """Exception raised when an invalid ReadIssue is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEReadIssueInvalidLabels(SEInvalidReadIssueException):
    """Exception raised when an invalid ``labels`` is provided."""


class SEReadIssueInvalidNumber(SEInvalidReadIssueException):
    """Exception raised when an invalid ``number`` is provided."""


class SEReadIssueInvalidUpdatedAt(SEInvalidReadIssueException):
    """Exception raised when an invalid ``updated_at`` is provided."""
