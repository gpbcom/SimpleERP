from __future__ import annotations

# First-party imports
from erp_devops.models.routing.exceptions.se_invalid_security_term_catalog_exception import (
    SEInvalidSecurityTermCatalogException,
)


class SESecurityTermCatalogInvalidTerms(SEInvalidSecurityTermCatalogException):
    """Exception raised when an invalid ``terms`` is provided."""
