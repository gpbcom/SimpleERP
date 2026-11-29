from __future__ import annotations

# First-party imports
from erp_devops.service.reads.exceptions.se_read_error import SEReadError


class SEReadNotFoundError(SEReadError):
    """Raised when the request, the draft or the ticket asked for does not exist."""
