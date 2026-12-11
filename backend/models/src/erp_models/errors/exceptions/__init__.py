from __future__ import annotations

from erp_models.errors.exceptions.error_catalog_exceptions import (
    SEErrorCatalogInvalidCodes,
    SEErrorCatalogUnknownCode,
    SEErrorCatalogUnreadable,
    SEInvalidErrorCatalogException,
)
from erp_models.errors.exceptions.error_code_entry_exceptions import (
    SEErrorCodeEntryInvalidAction,
    SEErrorCodeEntryInvalidReference,
    SEErrorCodeEntryInvalidTitle,
    SEErrorCodeEntryInvalidWhy,
    SEInvalidErrorCodeEntryException,
)

__all__ = [
    "SEErrorCatalogInvalidCodes",
    "SEErrorCatalogUnknownCode",
    "SEErrorCatalogUnreadable",
    "SEErrorCodeEntryInvalidAction",
    "SEErrorCodeEntryInvalidReference",
    "SEErrorCodeEntryInvalidTitle",
    "SEErrorCodeEntryInvalidWhy",
    "SEInvalidErrorCatalogException",
    "SEInvalidErrorCodeEntryException",
]
