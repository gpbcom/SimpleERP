from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidUserContextException(SEInvalidModelException):
    """Exception raised when an invalid UserContext is provided."""


class SEUserContextInvalidCompanyId(SEInvalidUserContextException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SEUserContextInvalidUserId(SEInvalidUserContextException):
    """Exception raised when an invalid ``user_id`` is provided."""
