from __future__ import annotations


class SEInvalidMaskedCopyException(Exception):
    """Exception raised when an invalid MaskedCopy is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMaskedCopyContentNotReady(SEInvalidMaskedCopyException):
    """Exception raised when a copy that is not ready carries content."""


class SEMaskedCopyInvalidCompanyId(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SEMaskedCopyInvalidCountry(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``country`` is provided."""


class SEMaskedCopyInvalidEvents(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``events`` is provided."""


class SEMaskedCopyInvalidLogs(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``logs`` is provided."""


class SEMaskedCopyInvalidMetrics(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``metrics`` is provided."""


class SEMaskedCopyInvalidRecords(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``records`` is provided."""


class SEMaskedCopyInvalidRefreshedAt(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``refreshed_at`` is provided."""


class SEMaskedCopyInvalidRunId(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEMaskedCopyInvalidState(SEInvalidMaskedCopyException):
    """Exception raised when an invalid ``state`` is provided."""
