from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidCompanySourceException(SEInvalidModelException):
    """Exception raised when an invalid CompanySource is provided."""


class SECompanySourceInvalidRoot(SEInvalidCompanySourceException):
    """Exception raised when an invalid ``root`` is provided."""
