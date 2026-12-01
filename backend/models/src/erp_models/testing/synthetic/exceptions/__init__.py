from __future__ import annotations

from erp_models.testing.synthetic.exceptions.synthetic_catalog_exceptions import (
    SEInvalidSyntheticCatalogException,
    SESyntheticCatalogInvalidCompanyWords,
    SESyntheticCatalogInvalidEmailDomain,
    SESyntheticCatalogInvalidFirstNames,
    SESyntheticCatalogInvalidLastNames,
    SESyntheticCatalogInvalidSectors,
    SESyntheticCatalogUnreadable,
)
from erp_models.testing.synthetic.exceptions.synthetic_company_exceptions import (
    SEInvalidSyntheticCompanyException,
    SESyntheticCompanyInvalidId,
    SESyntheticCompanyInvalidName,
    SESyntheticCompanyInvalidSector,
)
from erp_models.testing.synthetic.exceptions.synthetic_data_errors import (
    SESyntheticDataError,
    SESyntheticSectorUnknownError,
)
from erp_models.testing.synthetic.exceptions.synthetic_user_exceptions import (
    SEInvalidSyntheticUserException,
    SESyntheticUserInvalidCompanyId,
    SESyntheticUserInvalidEmail,
    SESyntheticUserInvalidId,
    SESyntheticUserInvalidName,
)

__all__ = [
    "SEInvalidSyntheticCatalogException",
    "SEInvalidSyntheticCompanyException",
    "SEInvalidSyntheticUserException",
    "SESyntheticCatalogInvalidCompanyWords",
    "SESyntheticCatalogInvalidEmailDomain",
    "SESyntheticCatalogInvalidFirstNames",
    "SESyntheticCatalogInvalidLastNames",
    "SESyntheticCatalogInvalidSectors",
    "SESyntheticCatalogUnreadable",
    "SESyntheticCompanyInvalidId",
    "SESyntheticCompanyInvalidName",
    "SESyntheticCompanyInvalidSector",
    "SESyntheticDataError",
    "SESyntheticSectorUnknownError",
    "SESyntheticUserInvalidCompanyId",
    "SESyntheticUserInvalidEmail",
    "SESyntheticUserInvalidId",
    "SESyntheticUserInvalidName",
]
