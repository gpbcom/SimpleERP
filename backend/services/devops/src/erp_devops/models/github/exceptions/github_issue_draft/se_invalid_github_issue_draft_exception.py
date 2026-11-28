from __future__ import annotations


class SEInvalidGithubIssueDraftException(Exception):
    """Exception raised when an invalid GithubIssueDraft is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
