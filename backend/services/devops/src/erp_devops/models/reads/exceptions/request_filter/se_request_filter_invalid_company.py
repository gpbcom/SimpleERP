from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.request_filter.se_invalid_request_filter_exception import (
    SEInvalidRequestFilterException,
)


class SERequestFilterInvalidCompany(SEInvalidRequestFilterException):
    """Exception raised when an invalid ``company`` is provided."""
