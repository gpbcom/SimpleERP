from __future__ import annotations


class SEInvalidRequestCostsPageException(Exception):
    """Exception raised when an invalid RequestCostsPage is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestCostsPageInvalidItems(SEInvalidRequestCostsPageException):
    """Exception raised when an invalid ``items`` is provided."""


class SERequestCostsPageInvalidPage(SEInvalidRequestCostsPageException):
    """Exception raised when an invalid ``page`` is provided."""


class SERequestCostsPageInvalidSize(SEInvalidRequestCostsPageException):
    """Exception raised when an invalid ``size`` is provided."""


class SERequestCostsPageInvalidTotal(SEInvalidRequestCostsPageException):
    """Exception raised when an invalid ``total`` is provided."""
