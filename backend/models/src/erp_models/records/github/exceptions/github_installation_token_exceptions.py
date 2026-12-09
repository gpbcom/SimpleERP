from __future__ import annotations


class SEInvalidGithubInstallationTokenException(Exception):
    """Exception raised when an invalid GithubInstallationToken is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubInstallationTokenInvalidExpiresAt(SEInvalidGithubInstallationTokenException):
    """Exception raised when an invalid ``expires_at`` is provided."""


class SEGithubInstallationTokenInvalidToken(SEInvalidGithubInstallationTokenException):
    """Exception raised when an invalid ``token`` is provided."""
