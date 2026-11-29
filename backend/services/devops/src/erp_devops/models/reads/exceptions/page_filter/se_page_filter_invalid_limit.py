from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.page_filter.se_invalid_page_filter_exception import SEInvalidPageFilterException


class SEPageFilterInvalidLimit(SEInvalidPageFilterException):
    """Exception raised when an invalid ``limit`` is provided."""
