from __future__ import annotations


class SEInvalidListingCountsException(Exception):
    """Exception raised when an invalid ListingCounts is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEListingCountsInvalidFacets(SEInvalidListingCountsException):
    """Exception raised when an invalid ``facets`` is provided."""


class SEListingCountsInvalidTotal(SEInvalidListingCountsException):
    """Exception raised when an invalid ``total`` is provided."""
