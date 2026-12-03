from __future__ import annotations

from erp_models.catalogs.yaml_catalogs.exceptions import SEYamlCatalogUnreadable


class SESampleCatalogInvalidNames(Exception):
    """Exception raised when invalid ``names`` are provided."""


class SESampleCatalogUnreadable(SEYamlCatalogUnreadable):
    """Raised when the sample catalogue cannot be read."""
