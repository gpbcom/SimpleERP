from __future__ import annotations


class SEInvalidListingQueryException(Exception):
    """Exception raised when an invalid ListingQuery is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEListingQueryInvalidCompany(SEInvalidListingQueryException):
    """Exception raised when an invalid ``company`` is provided."""


class SEListingQueryInvalidFilters(SEInvalidListingQueryException):
    """Exception raised when an invalid ``filters`` is provided."""


class SEListingQueryInvalidLimit(SEInvalidListingQueryException):
    """Exception raised when an invalid ``limit`` is provided."""


class SEListingQueryInvalidOffset(SEInvalidListingQueryException):
    """Exception raised when an invalid ``offset`` is provided."""


class SEListingQueryInvalidView(SEInvalidListingQueryException):
    """Exception raised when an invalid ``view`` is provided."""
