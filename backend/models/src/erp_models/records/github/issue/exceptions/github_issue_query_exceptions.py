from __future__ import annotations


class SEInvalidGithubIssueQueryException(Exception):
    """Exception raised when an invalid GithubIssueQuery is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubIssueQueryInvalidLabel(SEInvalidGithubIssueQueryException):
    """Exception raised when an invalid ``label`` is provided."""
