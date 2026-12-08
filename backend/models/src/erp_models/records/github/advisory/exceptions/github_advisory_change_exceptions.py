from __future__ import annotations


class SEInvalidGithubAdvisoryChangeException(Exception):
    """Exception raised when an invalid GithubAdvisoryChange is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubAdvisoryChangeInvalidState(SEInvalidGithubAdvisoryChangeException):
    """Exception raised when an invalid ``state`` is provided."""
