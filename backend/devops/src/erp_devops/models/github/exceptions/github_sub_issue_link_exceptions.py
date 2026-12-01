from __future__ import annotations


class SEInvalidGithubSubIssueLinkException(Exception):
    """Exception raised when an invalid GithubSubIssueLink is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubSubIssueLinkInvalidSubIssueId(SEInvalidGithubSubIssueLinkException):
    """Exception raised when an invalid ``sub_issue_id`` is provided."""
