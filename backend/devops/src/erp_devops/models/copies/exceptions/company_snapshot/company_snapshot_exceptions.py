from __future__ import annotations


class SEInvalidCompanySnapshotException(Exception):
    """Exception raised when an invalid CompanySnapshot is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SECompanySnapshotInvalidCompanyId(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SECompanySnapshotInvalidCountry(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``country`` is provided."""


class SECompanySnapshotInvalidEvents(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``events`` is provided."""


class SECompanySnapshotInvalidLogs(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``logs`` is provided."""


class SECompanySnapshotInvalidMetrics(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``metrics`` is provided."""


class SECompanySnapshotInvalidRecords(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``records`` is provided."""


class SECompanySnapshotInvalidSectors(SEInvalidCompanySnapshotException):
    """Exception raised when an invalid ``sectors`` is provided."""
