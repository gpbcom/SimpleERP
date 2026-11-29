from __future__ import annotations

# First-party imports
from erp_devops.service.reads.exceptions.se_read_error import SEReadError


class SEReadInvalidLimitError(SEReadError):
    """Raised when the limit is not between 1 and the server page size."""
