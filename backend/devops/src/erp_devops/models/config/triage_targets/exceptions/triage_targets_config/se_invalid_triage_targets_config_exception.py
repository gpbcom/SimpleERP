from __future__ import annotations


class SEInvalidTriageTargetsConfigException(Exception):
    """Exception raised when an invalid TriageTargetsConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
