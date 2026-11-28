from __future__ import annotations

from erp_ci.api.models.exceptions.se_openapi_error import SEOpenapiError


class SEOpenapiPackageCountError(SEOpenapiError):
    """Raised when the source folder of a service does not hold exactly one package."""
