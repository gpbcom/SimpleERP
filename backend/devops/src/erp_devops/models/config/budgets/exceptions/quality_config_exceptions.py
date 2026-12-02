from __future__ import annotations


class SEInvalidQualityConfigException(Exception):
    """Exception raised when an invalid QualityConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEQualityConfigInvalidMinRuns(SEInvalidQualityConfigException):
    """Exception raised when an invalid ``min_runs`` is provided."""
