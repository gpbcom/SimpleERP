from __future__ import annotations

# Standard library imports
from enum import StrEnum, unique


@unique
class WebhookEvent(StrEnum):
    """What a webhook tells.

    Attributes:
        REQUEST_STATUS_CHANGED (str): The status of a request changed.
    """

    REQUEST_STATUS_CHANGED = "request-status-changed"
