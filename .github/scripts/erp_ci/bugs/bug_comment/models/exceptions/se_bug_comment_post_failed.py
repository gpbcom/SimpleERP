from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEBugCommentPostFailed(SECiError):
    """Raised when ``gh`` cannot post the comment on the user's issue."""
