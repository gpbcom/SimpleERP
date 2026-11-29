from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidRecordRefException(SEInvalidModelException):
    """Exception raised when an invalid RecordRef is provided."""


class SERecordRefInvalidCompanyId(SEInvalidRecordRefException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SERecordRefInvalidRecordId(SEInvalidRecordRefException):
    """Exception raised when an invalid ``record_id`` is provided."""


class SERecordRefInvalidRecordType(SEInvalidRecordRefException):
    """Exception raised when an invalid ``record_type`` is provided."""
