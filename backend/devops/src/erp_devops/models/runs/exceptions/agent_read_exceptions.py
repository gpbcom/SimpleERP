from __future__ import annotations


class SEInvalidAgentReadException(Exception):
    """Exception raised when an invalid AgentRead is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEAgentReadInvalidCustomerRef(SEInvalidAgentReadException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEAgentReadInvalidReference(SEInvalidAgentReadException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEAgentReadInvalidTarget(SEInvalidAgentReadException):
    """Exception raised when an invalid ``target`` is provided."""
