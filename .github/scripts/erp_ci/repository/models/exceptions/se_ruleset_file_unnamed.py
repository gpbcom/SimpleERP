from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SERulesetFileUnnamed(SECiError):
    """Raised when a ruleset file has no name."""
