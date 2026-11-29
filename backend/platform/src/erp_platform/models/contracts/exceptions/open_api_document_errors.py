from __future__ import annotations


class SEOpenApiDocumentError(Exception):
    """Base class for every error raised while reading an OpenAPI document."""


class SEOpenApiDocumentUnreadableError(SEOpenApiDocumentError):
    """Raised when an OpenAPI document cannot be read or is not a JSON object."""
