from __future__ import annotations

# First-party imports
from erp_devops.service.reads.exceptions.se_read_error import SEReadError


class SEReadInvalidViewError(SEReadError):
    """Raised when the view asked for is not one the list names."""
