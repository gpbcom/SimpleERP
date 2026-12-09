from __future__ import annotations


class SEInvalidRequestRatingException(Exception):
    """Exception raised when an invalid RequestRating is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestRatingInvalidCompany(SEInvalidRequestRatingException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestRatingInvalidRatedAt(SEInvalidRequestRatingException):
    """Exception raised when an invalid ``rated_at`` is provided."""


class SERequestRatingInvalidRating(SEInvalidRequestRatingException):
    """Exception raised when an invalid ``rating`` is provided."""


class SERequestRatingInvalidRequest(SEInvalidRequestRatingException):
    """Exception raised when an invalid ``request`` is provided."""
