from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEOpenapiError(SECiError):
    """Base class for every error raised while exporting the OpenAPI document of a service."""
