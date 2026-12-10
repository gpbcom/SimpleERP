from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidOpenApiDocumentException(SEInvalidModelException):
    """Exception raised when an invalid OpenApiDocument is provided."""


class SEOpenApiDocumentInvalidRoot(SEInvalidOpenApiDocumentException):
    """Exception raised when an invalid ``root`` is provided."""
