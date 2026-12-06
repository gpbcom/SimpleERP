from __future__ import annotations


class SEInvalidGithubAdvisoryException(Exception):
    """Exception raised when an invalid GithubAdvisory is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubAdvisoryInvalidGhsaId(SEInvalidGithubAdvisoryException):
    """Exception raised when an invalid ``ghsa_id`` is provided."""


class SEGithubAdvisoryInvalidHtmlUrl(SEInvalidGithubAdvisoryException):
    """Exception raised when an invalid ``html_url`` is provided."""
