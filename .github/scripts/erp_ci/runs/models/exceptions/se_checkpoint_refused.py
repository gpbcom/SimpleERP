from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SECheckpointRefused(SECiError):
    """Raised when a checkpoint, a path or a change to the stored checkpoint is refused, with nothing written."""
