from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SESpecIdsFailed(SECiError):
    """Raised when the harness command ``spec_ids.py`` fails or prints anything but its JSON object."""
