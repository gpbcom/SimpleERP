from __future__ import annotations


class SEInvalidFactoryOfferException(Exception):
    """Exception raised when an invalid FactoryOffer is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEFactoryOfferChoiceWithoutDate(SEInvalidFactoryOfferException):
    """Exception raised when a ``choice`` and its ``chosen_at`` are not given together."""


class SEFactoryOfferInvalidChoice(SEInvalidFactoryOfferException):
    """Exception raised when an invalid ``choice`` is provided."""


class SEFactoryOfferInvalidChosenAt(SEInvalidFactoryOfferException):
    """Exception raised when an invalid ``chosen_at`` is provided."""


class SEFactoryOfferInvalidFactoryLink(SEInvalidFactoryOfferException):
    """Exception raised when an invalid ``factory_link`` is provided."""


class SEFactoryOfferInvalidOfferedAt(SEInvalidFactoryOfferException):
    """Exception raised when an invalid ``offered_at`` is provided."""


class SEFactoryOfferInvalidRequest(SEInvalidFactoryOfferException):
    """Exception raised when an invalid ``request`` is provided."""


class SEFactoryOfferInvalidText(SEInvalidFactoryOfferException):
    """Exception raised when an invalid ``text`` is provided."""
