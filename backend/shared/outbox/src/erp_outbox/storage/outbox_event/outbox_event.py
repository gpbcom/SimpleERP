from __future__ import annotations

# Standard library imports
from typing import NamedTuple

# First-party imports
from erp_models.events.envelope import EventEnvelope


class OutboxEvent(NamedTuple):
    """One event waiting in the outbox, as the relay reads it.

    Attributes:
        sequence (int): The primary key of the row and the order of writing, with which the store marks a batch.
        envelope (EventEnvelope): The event to publish.
    """

    sequence: int
    envelope: EventEnvelope
