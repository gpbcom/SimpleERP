from __future__ import annotations


class SEInvalidRatingGivingException(Exception):
    """Exception raised when an invalid RatingGiving is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERatingGivingInvalidRating(SEInvalidRatingGivingException):
    """Exception raised when an invalid ``rating`` is provided."""
