from __future__ import annotations


class SEInvalidQualitySummaryException(Exception):
    """Exception raised when an invalid QualitySummary is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEQualitySummaryInvalidEnough(SEInvalidQualitySummaryException):
    """Exception raised when an invalid ``enough`` is provided."""


class SEQualitySummaryInvalidFigures(SEInvalidQualitySummaryException):
    """Exception raised when an invalid ``figures`` is provided."""


class SEQualitySummaryInvalidKinds(SEInvalidQualitySummaryException):
    """Exception raised when an invalid ``kinds`` is provided."""


class SEQualitySummaryInvalidMessage(SEInvalidQualitySummaryException):
    """Exception raised when an invalid ``message`` is provided."""


class SEQualitySummaryInvalidPeriodFrom(SEInvalidQualitySummaryException):
    """Exception raised when an invalid ``period_from`` is provided."""


class SEQualitySummaryInvalidPeriodTo(SEInvalidQualitySummaryException):
    """Exception raised when an invalid ``period_to`` is provided."""
