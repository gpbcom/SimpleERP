from __future__ import annotations

# First-party imports
from erp_models.exceptions import SEError


class SEOutboxError(SEError):
    """Base class for every error raised while storing or publishing an outbox event."""


class SEOutboxPublishError(SEOutboxError):
    """Raised when the publisher refuses an event."""


class SEOutboxStoreError(SEOutboxError):
    """Raised when the outbox table cannot be read or written."""
