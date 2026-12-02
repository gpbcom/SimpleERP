from __future__ import annotations


class SEInvalidCopySummaryException(Exception):
    """Exception raised when an invalid CopySummary is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SECopySummaryInvalidCompanyId(SEInvalidCopySummaryException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SECopySummaryInvalidRefreshedAt(SEInvalidCopySummaryException):
    """Exception raised when an invalid ``refreshed_at`` is provided."""


class SECopySummaryInvalidRunId(SEInvalidCopySummaryException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SECopySummaryInvalidState(SEInvalidCopySummaryException):
    """Exception raised when an invalid ``state`` is provided."""
