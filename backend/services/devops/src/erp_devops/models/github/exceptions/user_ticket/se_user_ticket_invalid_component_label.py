from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.user_ticket.se_invalid_user_ticket_exception import (
    SEInvalidUserTicketException,
)


class SEUserTicketInvalidComponentLabel(SEInvalidUserTicketException):
    """Exception raised when an invalid ``component_label`` is provided."""
