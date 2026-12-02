from __future__ import annotations


class SEInvalidMcpServerEntryException(Exception):
    """Exception raised when an invalid McpServerEntry is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMcpServerEntryInvalidHeaders(SEInvalidMcpServerEntryException):
    """Exception raised when an invalid ``headers`` is provided."""


class SEMcpServerEntryInvalidType(SEInvalidMcpServerEntryException):
    """Exception raised when an invalid ``type`` is provided."""


class SEMcpServerEntryInvalidUrl(SEInvalidMcpServerEntryException):
    """Exception raised when an invalid ``url`` is provided."""
