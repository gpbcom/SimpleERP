from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidRawConfigurationException(SEInvalidModelException):
    """Exception raised when an invalid RawConfiguration is provided."""


class SERawConfigurationInvalidRoot(SEInvalidRawConfigurationException):
    """Exception raised when an invalid ``root`` is provided."""
