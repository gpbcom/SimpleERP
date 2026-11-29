from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidCountryRulesConfigException(SEInvalidModelException):
    """Exception raised when an invalid CountryRulesConfig is provided.

    Notes:
        It does not subclass ``ValueError``, so that Pydantic does not wrap it in a ``ValidationError``.
    """


class SECountryRulesConfigInvalidPacksDir(SEInvalidCountryRulesConfigException):
    """Exception raised when an invalid ``packs_dir`` is provided."""
