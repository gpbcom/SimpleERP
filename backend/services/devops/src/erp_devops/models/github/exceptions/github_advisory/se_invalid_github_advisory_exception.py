from __future__ import annotations


class SEInvalidGithubAdvisoryException(Exception):
    """Exception raised when an invalid GithubAdvisory is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
