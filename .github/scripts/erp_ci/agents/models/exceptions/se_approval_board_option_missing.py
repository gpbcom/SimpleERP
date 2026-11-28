from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEApprovalBoardOptionMissing(SECiError):
    """Raised when the board has no Backlog option to move a card back to."""
