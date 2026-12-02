from __future__ import annotations

from erp_ci.commands.models.exceptions import SECiError


class SEBugCommentRecordInvalid(SECiError):
    """Raised when the reproduction record cannot be read, or holds an outcome the comment does not know."""
