from __future__ import annotations

# First-party imports
from erp_devops.models.sanitising.exceptions.se_invalid_sanitiser_catalog_exception import (
    SEInvalidSanitiserCatalogException,
)


class SESanitiserCatalogInvalidPatterns(SEInvalidSanitiserCatalogException):
    """Exception raised when an invalid ``patterns`` is provided."""
