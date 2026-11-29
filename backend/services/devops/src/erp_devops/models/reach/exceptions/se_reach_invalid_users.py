from __future__ import annotations

from erp_devops.models.reach.exceptions.se_invalid_reach_exception import SEInvalidReachException


class SEReachInvalidUsers(SEInvalidReachException):
    """Exception raised when an invalid ``users`` is provided."""
