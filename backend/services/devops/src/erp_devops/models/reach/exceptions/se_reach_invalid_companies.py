from __future__ import annotations

from erp_devops.models.reach.exceptions.se_invalid_reach_exception import SEInvalidReachException


class SEReachInvalidCompanies(SEInvalidReachException):
    """Exception raised when an invalid ``companies`` is provided."""
