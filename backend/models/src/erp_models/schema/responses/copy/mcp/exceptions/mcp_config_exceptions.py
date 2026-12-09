from __future__ import annotations


class SEInvalidMcpConfigException(Exception):
    """Exception raised when an invalid McpConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMcpConfigInvalidMcpServers(SEInvalidMcpConfigException):
    """Exception raised when an invalid ``mcp_servers`` is provided."""
