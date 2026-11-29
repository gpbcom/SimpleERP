from __future__ import annotations


class SESecretError(Exception):
    """Base class for every error raised while reading a secret."""


class SESecretUnreadableError(SESecretError):
    """Raised when a secret is missing, is empty or is named by a key that is not a plain file name."""
