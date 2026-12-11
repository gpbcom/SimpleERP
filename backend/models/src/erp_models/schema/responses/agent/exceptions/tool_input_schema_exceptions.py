from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidToolInputSchemaException(SEInvalidModelException):
    """Exception raised when an invalid ToolInputSchema is provided."""


class SEToolInputSchemaInvalidRoot(SEInvalidToolInputSchemaException):
    """Exception raised when an invalid ``root`` is provided."""
