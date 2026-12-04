from __future__ import annotations


class SEInvalidConfigSectionException(Exception):
    """Exception raised when an invalid configuration section is provided."""


class SEConfigSectionInvalidKey(SEInvalidConfigSectionException):
    """Exception raised when an invalid ``_key`` field is provided."""
