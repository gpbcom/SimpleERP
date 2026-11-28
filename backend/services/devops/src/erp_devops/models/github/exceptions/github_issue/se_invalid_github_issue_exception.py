from __future__ import annotations


class SEInvalidGithubIssueException(Exception):
    """Exception raised when an invalid GithubIssue is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
