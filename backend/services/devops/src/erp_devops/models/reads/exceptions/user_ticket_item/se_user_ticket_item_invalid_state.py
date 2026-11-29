from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.user_ticket_item.se_invalid_user_ticket_item_exception import (
    SEInvalidUserTicketItemException,
)


class SEUserTicketItemInvalidState(SEInvalidUserTicketItemException):
    """Exception raised when an invalid ``state`` is provided."""
