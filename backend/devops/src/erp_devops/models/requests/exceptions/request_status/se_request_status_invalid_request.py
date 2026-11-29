from __future__ import annotations

from erp_devops.models.requests.exceptions.request_status.se_invalid_request_status_exception import (
    SEInvalidRequestStatusException,
)


class SERequestStatusInvalidRequest(SEInvalidRequestStatusException):
    """Exception raised when an invalid ``request`` is provided."""
