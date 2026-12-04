from __future__ import annotations


class SEInvalidQualityReportException(Exception):
    """Exception raised when an invalid QualityReport is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEQualityReportInvalidEnough(SEInvalidQualityReportException):
    """Exception raised when an invalid ``enough`` is provided."""


class SEQualityReportInvalidMessage(SEInvalidQualityReportException):
    """Exception raised when an invalid ``message`` is provided."""


class SEQualityReportInvalidOverall(SEInvalidQualityReportException):
    """Exception raised when an invalid ``overall`` is provided."""


class SEQualityReportInvalidPerKind(SEInvalidQualityReportException):
    """Exception raised when an invalid ``per_kind`` is provided."""


class SEQualityReportInvalidPeriodFrom(SEInvalidQualityReportException):
    """Exception raised when an invalid ``period_from`` is provided."""


class SEQualityReportInvalidPeriodTo(SEInvalidQualityReportException):
    """Exception raised when an invalid ``period_to`` is provided."""
