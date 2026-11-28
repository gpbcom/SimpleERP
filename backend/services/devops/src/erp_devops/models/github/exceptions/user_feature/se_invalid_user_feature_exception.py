from __future__ import annotations


class SEInvalidUserFeatureException(Exception):
    """Exception raised when an invalid UserFeature is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
