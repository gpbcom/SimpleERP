from __future__ import annotations


class SEInvalidRequestOfferChoiceException(Exception):
    """Exception raised when an invalid RequestOfferChoice is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestOfferChoiceInvalidChoice(SEInvalidRequestOfferChoiceException):
    """Exception raised when an invalid ``choice`` is provided."""


class SERequestOfferChoiceInvalidChosenAt(SEInvalidRequestOfferChoiceException):
    """Exception raised when an invalid ``chosen_at`` is provided."""


class SERequestOfferChoiceInvalidCompany(SEInvalidRequestOfferChoiceException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestOfferChoiceInvalidRequest(SEInvalidRequestOfferChoiceException):
    """Exception raised when an invalid ``request`` is provided."""
