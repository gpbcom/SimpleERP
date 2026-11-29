from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.user_ticket_detail.se_invalid_user_ticket_detail_exception import (
    SEInvalidUserTicketDetailException,
)


class SEUserTicketDetailInvalidState(SEInvalidUserTicketDetailException):
    """Exception raised when an invalid ``state`` is provided."""
