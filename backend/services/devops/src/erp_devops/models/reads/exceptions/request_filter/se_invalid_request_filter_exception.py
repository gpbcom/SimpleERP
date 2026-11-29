from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.page_filter.se_invalid_page_filter_exception import SEInvalidPageFilterException


class SEInvalidRequestFilterException(SEInvalidPageFilterException):
    """Exception raised when an invalid RequestFilter is provided."""
