from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.list_page.se_invalid_list_page_exception import SEInvalidListPageException


class SEListPageInvalidItems(SEInvalidListPageException):
    """Exception raised when an invalid ``items`` is provided."""
