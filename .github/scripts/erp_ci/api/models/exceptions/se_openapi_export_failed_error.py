from __future__ import annotations

from erp_ci.api.models.exceptions.se_openapi_error import SEOpenapiError


class SEOpenapiExportFailedError(SEOpenapiError):
    """Raised when the application of a service cannot be imported, built or described."""
