from __future__ import annotations


class SEInvalidReadRequestException(Exception):
    """Exception raised when an invalid ReadRequest is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEReadRequestInvalidReference(SEInvalidReadRequestException):
    """Exception raised when an invalid ``reference`` is provided."""


class SEReadRequestInvalidRepository(SEInvalidReadRequestException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEReadRequestInvalidRequest(SEInvalidReadRequestException):
    """Exception raised when an invalid ``request`` is provided."""


class SEReadRequestInvalidRunCustomerRef(SEInvalidReadRequestException):
    """Exception raised when an invalid ``run_customer_ref`` is provided."""


class SEReadRequestInvalidRunId(SEInvalidReadRequestException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SEReadRequestInvalidTarget(SEInvalidReadRequestException):
    """Exception raised when an invalid ``target`` is provided."""


class SEReadRequestInvalidTargetCustomerRef(SEInvalidReadRequestException):
    """Exception raised when an invalid ``target_customer_ref`` is provided."""
