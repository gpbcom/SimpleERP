from __future__ import annotations

# First-party imports
from erp_devops.models.sanitising.exceptions.se_invalid_sanitiser_catalog_exception import (
    SEInvalidSanitiserCatalogException,
)


class SESanitiserCatalogUnreadable(SEInvalidSanitiserCatalogException):
    """Exception raised when the SanitiserCatalog file cannot be read."""
