from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.request_item.se_invalid_request_item_exception import (
    SEInvalidRequestItemException,
)


class SERequestItemPrivateWithDetails(SEInvalidRequestItemException):
    """Exception raised when a private request holds a text, an issue or an example."""
