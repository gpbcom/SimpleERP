from __future__ import annotations


class SEInvalidDevOpsAgentReadException(Exception):
    """Exception raised when an invalid DevOpsAgentRead is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDevOpsAgentReadInvalidCustomerRef(SEInvalidDevOpsAgentReadException):
    """Exception raised when an invalid ``customer_ref`` is provided."""


class SEDevOpsAgentReadInvalidReference(SEInvalidDevOpsAgentReadException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEDevOpsAgentReadInvalidTarget(SEInvalidDevOpsAgentReadException):
    """Exception raised when an invalid ``target`` is provided."""
