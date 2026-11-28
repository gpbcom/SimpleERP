from __future__ import annotations


class SEInvalidBugOrFeatureRequestException(Exception):
    """Exception raised when an invalid BugOrFeatureRequest is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
