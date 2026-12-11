from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidLoggerConfigurationException(SEInvalidModelException):
    """Exception raised when an invalid LoggerConfiguration is provided."""


class SELoggerConfigurationInvalidRoot(SEInvalidLoggerConfigurationException):
    """Exception raised when an invalid ``root`` is provided."""
