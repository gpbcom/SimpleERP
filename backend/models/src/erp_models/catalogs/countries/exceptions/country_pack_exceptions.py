from __future__ import annotations

from erp_models.catalogs.yaml_catalogs.exceptions import SEYamlCatalogUnreadable
from erp_models.exceptions import SEInvalidModelException


class SEInvalidCountryPackException(SEInvalidModelException):
    """Exception raised when an invalid CountryPack is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SECountryPackInvalidCountry(SEInvalidCountryPackException):
    """Exception raised when an invalid ``country`` is provided."""


class SECountryPackInvalidRules(SEInvalidCountryPackException):
    """Exception raised when an invalid ``rules`` is provided."""


class SECountryPackInvalidVersion(SEInvalidCountryPackException):
    """Exception raised when an invalid ``version`` is provided."""


class SECountryPackUnreadable(SEInvalidCountryPackException, SEYamlCatalogUnreadable):
    """Exception raised when a country pack file cannot be read."""
