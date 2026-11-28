from __future__ import annotations

from erp_devops.models.health.exceptions.se_invalid_service_health_exception import SEInvalidServiceHealthException


class SEServiceHealthInvalidStatus(SEInvalidServiceHealthException):
    """Exception raised when an invalid ``status`` is provided."""
