from __future__ import annotations


class SEInvalidGithubAdvisoryDraftException(Exception):
    """Exception raised when an invalid GithubAdvisoryDraft is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
