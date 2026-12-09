from __future__ import annotations


class SEInvalidOfferChoosingException(Exception):
    """Exception raised when an invalid OfferChoosing is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEOfferChoosingInvalidChoice(SEInvalidOfferChoosingException):
    """Exception raised when an invalid ``choice`` is provided."""
