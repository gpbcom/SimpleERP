from __future__ import annotations

# First-party imports
from erp_devops.models.routing.exceptions.se_invalid_security_term_catalog_exception import (
    SEInvalidSecurityTermCatalogException,
)


class SESecurityTermCatalogUnreadable(SEInvalidSecurityTermCatalogException):
    """Exception raised when the SecurityTermCatalog file cannot be read."""
