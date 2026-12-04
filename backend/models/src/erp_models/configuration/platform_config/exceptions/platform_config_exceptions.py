from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidPlatformConfigException(SEInvalidModelException):
    """Exception raised when an invalid PlatformConfig is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SEPlatformConfigInvalidErrorCodesPath(SEInvalidPlatformConfigException):
    """Exception raised when an invalid ``error_codes_path`` is provided."""


class SEPlatformConfigInvalidPublicPaths(SEInvalidPlatformConfigException):
    """Exception raised when an invalid ``public_paths`` is provided."""
