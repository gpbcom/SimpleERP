from __future__ import annotations

# First-party imports
from erp_devops.service.reads.exceptions.se_read_error import SEReadError


class SEReadSourceRefusedError(SEReadError):
    """Raised when GitHub refuses a read, which no retry can change."""
