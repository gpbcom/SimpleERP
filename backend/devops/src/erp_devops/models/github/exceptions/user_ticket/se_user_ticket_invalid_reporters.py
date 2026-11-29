from __future__ import annotations

# First-party imports
from erp_devops.models.github.exceptions.user_ticket.se_invalid_user_ticket_exception import (
    SEInvalidUserTicketException,
)


class SEUserTicketInvalidReporters(SEInvalidUserTicketException):
    """Exception raised when an invalid ``reporters`` is provided."""
