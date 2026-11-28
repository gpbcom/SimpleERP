from __future__ import annotations

from erp_devops.storage.secrets.exceptions.se_secret_error import SESecretError


class SESecretUnreadableError(SESecretError):
    """Raised when a secret is missing, is empty or is named by a key that is not a plain file name."""
