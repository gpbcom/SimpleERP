from __future__ import annotations


class SEInvalidListPageException(Exception):
    """Exception raised when an invalid ListPage is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEListPageInvalidFacets(SEInvalidListPageException):
    """Exception raised when an invalid ``facets`` is provided."""


class SEListPageInvalidItems(SEInvalidListPageException):
    """Exception raised when an invalid ``items`` is provided."""


class SEListPageInvalidNextCursor(SEInvalidListPageException):
    """Exception raised when an invalid ``next_cursor`` is provided."""


class SEListPageInvalidTotal(SEInvalidListPageException):
    """Exception raised when an invalid ``total`` is provided."""
