from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidMcpToolArgumentsException(SEInvalidModelException):
    """Exception raised when an invalid McpToolArguments is provided."""


class SEMcpToolArgumentsInvalidRoot(SEInvalidMcpToolArgumentsException):
    """Exception raised when an invalid ``root`` is provided."""
