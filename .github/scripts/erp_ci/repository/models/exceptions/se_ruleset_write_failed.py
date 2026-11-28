from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SERulesetWriteFailed(SECiError):
    """Raised when GitHub refuses to create or replace a ruleset."""
