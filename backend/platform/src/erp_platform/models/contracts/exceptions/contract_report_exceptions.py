from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidContractReportException(SEInvalidModelException):
    """Exception raised when an invalid ContractReport is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEContractReportInvalidBreakingChanges(SEInvalidContractReportException):
    """Exception raised when an invalid ``breaking_changes`` is provided."""


class SEContractReportInvalidStale(SEInvalidContractReportException):
    """Exception raised when an invalid ``stale`` is provided."""
