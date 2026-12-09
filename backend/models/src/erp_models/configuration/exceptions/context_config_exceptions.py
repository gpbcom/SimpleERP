from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidContextConfigException(SEInvalidModelException):
    """Exception raised when an invalid ContextConfig is provided."""


class SEContextConfigInvalidCompanyHeader(SEInvalidContextConfigException):
    """Exception raised when an invalid ``company_header`` is provided."""


class SEContextConfigInvalidPublicPaths(SEInvalidContextConfigException):
    """Exception raised when an invalid ``public_paths`` is provided."""


class SEContextConfigInvalidRequestHeader(SEInvalidContextConfigException):
    """Exception raised when an invalid ``request_header`` is provided."""


class SEContextConfigInvalidUserHeader(SEInvalidContextConfigException):
    """Exception raised when an invalid ``user_header`` is provided."""
