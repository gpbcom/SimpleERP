from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SECheckpointUnreadable(SECiError):
    """Raised when GitHub or a stored checkpoint cannot be read."""
