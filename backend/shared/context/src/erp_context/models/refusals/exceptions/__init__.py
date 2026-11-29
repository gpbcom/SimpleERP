from __future__ import annotations

from erp_context.models.refusals.exceptions.access_errors import (
    SEAccessDeniedError,
    SEAccessError,
    SEAccessNoCompanyError,
    SEAccessNoUserError,
)
from erp_context.models.refusals.exceptions.problem_exceptions import (
    SEInvalidProblemException,
    SEProblemInvalidAction,
    SEProblemInvalidCode,
    SEProblemInvalidDetail,
    SEProblemInvalidInstance,
    SEProblemInvalidReference,
    SEProblemInvalidStatus,
    SEProblemInvalidTitle,
    SEProblemInvalidType,
)
from erp_context.models.refusals.exceptions.refusal_catalog_exceptions import (
    SEInvalidRefusalCatalogException,
    SERefusalCatalogInvalidEntries,
    SERefusalCatalogUnreadable,
)
from erp_context.models.refusals.exceptions.refusal_code_exceptions import (
    SEInvalidRefusalCodeException,
    SERefusalCodeInvalidActionKey,
    SERefusalCodeInvalidCode,
    SERefusalCodeInvalidReason,
    SERefusalCodeInvalidReference,
    SERefusalCodeInvalidStatus,
    SERefusalCodeInvalidTitleKey,
    SERefusalCodeInvalidWhyKey,
)

__all__ = [
    "SEAccessDeniedError",
    "SEAccessError",
    "SEAccessNoCompanyError",
    "SEAccessNoUserError",
    "SEInvalidProblemException",
    "SEInvalidRefusalCatalogException",
    "SEInvalidRefusalCodeException",
    "SEProblemInvalidAction",
    "SEProblemInvalidCode",
    "SEProblemInvalidDetail",
    "SEProblemInvalidInstance",
    "SEProblemInvalidReference",
    "SEProblemInvalidStatus",
    "SEProblemInvalidTitle",
    "SEProblemInvalidType",
    "SERefusalCatalogInvalidEntries",
    "SERefusalCatalogUnreadable",
    "SERefusalCodeInvalidActionKey",
    "SERefusalCodeInvalidCode",
    "SERefusalCodeInvalidReason",
    "SERefusalCodeInvalidReference",
    "SERefusalCodeInvalidStatus",
    "SERefusalCodeInvalidTitleKey",
    "SERefusalCodeInvalidWhyKey",
]
