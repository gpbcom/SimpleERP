from __future__ import annotations


class SEInvalidUserFeatureItemException(Exception):
    """Exception raised when an invalid UserFeatureItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
