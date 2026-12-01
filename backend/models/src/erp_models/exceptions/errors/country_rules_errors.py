from __future__ import annotations

from erp_models.exceptions import SEError


class SECountryRulesError(SEError):
    """Base class for every error raised while reading a country rule."""


class SECountryPackNotFoundError(SECountryRulesError):
    """Raised when a country pack cannot be found."""


class SECountryRuleNotFoundError(SECountryRulesError):
    """Raised when a country rule cannot be found."""


class SECountryRuleNotInForceError(SECountryRulesError):
    """Raised when a country rule has no version in force on the requested date."""
