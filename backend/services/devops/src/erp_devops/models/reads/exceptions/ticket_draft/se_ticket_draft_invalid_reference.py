from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.ticket_draft.se_invalid_ticket_draft_exception import (
    SEInvalidTicketDraftException,
)


class SETicketDraftInvalidReference(SEInvalidTicketDraftException):
    """Exception raised when an invalid ``reference`` is provided."""
