from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidSyntheticCatalogException(SEInvalidModelException):
    """Exception raised when an invalid SyntheticCatalog is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SESyntheticCatalogInvalidCompanyWords(SEInvalidSyntheticCatalogException):
    """Exception raised when an invalid ``company_words`` is provided."""


class SESyntheticCatalogInvalidEmailDomain(SEInvalidSyntheticCatalogException):
    """Exception raised when an invalid ``email_domain`` is provided."""


class SESyntheticCatalogInvalidFirstNames(SEInvalidSyntheticCatalogException):
    """Exception raised when an invalid ``first_names`` is provided."""


class SESyntheticCatalogInvalidLastNames(SEInvalidSyntheticCatalogException):
    """Exception raised when an invalid ``last_names`` is provided."""


class SESyntheticCatalogInvalidSectors(SEInvalidSyntheticCatalogException):
    """Exception raised when an invalid ``sectors`` is provided."""


class SESyntheticCatalogUnreadable(SEInvalidSyntheticCatalogException):
    """Exception raised when the synthetic catalogue file cannot be read."""
