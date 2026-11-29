from __future__ import annotations

# First-party imports
from erp_devops.service.reads.exceptions.se_read_error import SEReadError


class SEReadInvalidCursorError(SEReadError):
    """Raised when the cursor is not one the service gave."""
