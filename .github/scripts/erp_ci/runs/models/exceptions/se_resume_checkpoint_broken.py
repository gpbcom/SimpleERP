from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEResumeCheckpointBroken(SECiError):
    """Raised when the checkpoint of a run cannot be read, is not a JSON object or lacks or misuses a field."""
