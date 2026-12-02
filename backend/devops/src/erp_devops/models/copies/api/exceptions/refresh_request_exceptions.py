from __future__ import annotations


class SEInvalidRefreshRequestException(Exception):
    """Exception raised when an invalid RefreshRequest is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERefreshRequestInvalidCompanyId(SEInvalidRefreshRequestException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SERefreshRequestInvalidRunId(SEInvalidRefreshRequestException):
    """Exception raised when an invalid ``run_id`` is provided."""
