from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidCountryRuleException(SEInvalidModelException):
    """Exception raised when an invalid CountryRule is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SECountryRuleInvalidRule(SEInvalidCountryRuleException):
    """Exception raised when an invalid ``rule`` is provided."""


class SECountryRuleInvalidVersions(SEInvalidCountryRuleException):
    """Exception raised when an invalid ``versions`` is provided."""


class SECountryRuleOverlappingVersions(SEInvalidCountryRuleException):
    """Exception raised when the versions of a country rule overlap."""
