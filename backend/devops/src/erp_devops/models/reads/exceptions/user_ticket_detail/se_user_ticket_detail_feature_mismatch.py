from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.user_ticket_detail.se_invalid_user_ticket_detail_exception import (
    SEInvalidUserTicketDetailException,
)


class SEUserTicketDetailFeatureMismatch(SEInvalidUserTicketDetailException):
    """Exception raised when the feature is not the one of the ticket."""
