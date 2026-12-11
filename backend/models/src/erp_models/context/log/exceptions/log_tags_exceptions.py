from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidLogTagsException(SEInvalidModelException):
    """Exception raised when an invalid LogTags is provided."""


class SELogTagsInvalidCompany(SEInvalidLogTagsException):
    """Exception raised when an invalid ``company`` is provided."""


class SELogTagsInvalidEndpoint(SEInvalidLogTagsException):
    """Exception raised when an invalid ``endpoint`` is provided."""


class SELogTagsInvalidFeature(SEInvalidLogTagsException):
    """Exception raised when an invalid ``feature`` is provided."""


class SELogTagsInvalidRequest(SEInvalidLogTagsException):
    """Exception raised when an invalid ``request`` is provided."""
