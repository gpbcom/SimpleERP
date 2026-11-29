from __future__ import annotations


class SEInvalidGithubIssueException(Exception):
    """Exception raised when an invalid GithubIssue is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubIssueInvalidHtmlUrl(SEInvalidGithubIssueException):
    """Exception raised when an invalid ``html_url`` is provided."""


class SEGithubIssueInvalidId(SEInvalidGithubIssueException):
    """Exception raised when an invalid ``id`` is provided."""


class SEGithubIssueInvalidNumber(SEInvalidGithubIssueException):
    """Exception raised when an invalid ``number`` is provided."""
