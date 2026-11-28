from __future__ import annotations

from erp_devops.models.requests.exceptions.request_status.se_invalid_request_status_exception import (
    SEInvalidRequestStatusException,
)


class SERequestStatusShippedWithoutRelease(SEInvalidRequestStatusException):
    """Exception raised when a shipped request has no ``release``."""
