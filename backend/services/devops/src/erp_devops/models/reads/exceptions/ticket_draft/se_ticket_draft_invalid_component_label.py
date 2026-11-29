from __future__ import annotations

# First-party imports
from erp_devops.models.reads.exceptions.ticket_draft.se_invalid_ticket_draft_exception import (
    SEInvalidTicketDraftException,
)


class SETicketDraftInvalidComponentLabel(SEInvalidTicketDraftException):
    """Exception raised when an invalid ``component_label`` is provided."""
