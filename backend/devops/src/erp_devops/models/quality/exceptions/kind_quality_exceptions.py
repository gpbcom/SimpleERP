from __future__ import annotations


class SEInvalidKindQualityException(Exception):
    """Exception raised when an invalid KindQuality is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEKindQualityInvalidFigures(SEInvalidKindQualityException):
    """Exception raised when an invalid ``figures`` is provided."""


class SEKindQualityInvalidKind(SEInvalidKindQualityException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEKindQualityInvalidMessage(SEInvalidKindQualityException):
    """Exception raised when an invalid ``message`` is provided."""


class SEKindQualityInvalidRunCount(SEInvalidKindQualityException):
    """Exception raised when an invalid ``run_count`` is provided."""
