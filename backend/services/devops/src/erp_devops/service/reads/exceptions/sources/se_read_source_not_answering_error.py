from __future__ import annotations

# First-party imports
from erp_devops.service.reads.exceptions.se_read_error import SEReadError


class SEReadSourceNotAnsweringError(SEReadError):
    """Raised when GitHub cannot be reached, times out or is overloaded."""
