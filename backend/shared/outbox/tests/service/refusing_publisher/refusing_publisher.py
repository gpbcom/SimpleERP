from __future__ import annotations

from logging import Logger
from typing import Optional

from erp_models.events.envelope import EventEnvelope
from erp_models.exceptions.errors import SEOutboxPublishError
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


class RefusingPublisher(RecordingPublisher):
    """A publisher that refuses some calls, then records like ``RecordingPublisher``.

    Attributes:
        refusals (int): How many calls to refuse, after the accepted ones.
        first_accepted (int): How many of the first calls to accept before refusing.
        calls (int): How many calls were made.
    """

    def __init__(self, refusals: int, first_accepted: int = 0, logger: Optional[Logger] = None) -> None:
        """Create the publisher.

        Args:
            refusals (int): How many calls to refuse, after the accepted ones, before recording again.
            first_accepted (int): How many of the first calls to accept before refusing.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.refusals = refusals
        self.first_accepted = first_accepted
        self.calls = 0

    def publish(self, envelope: EventEnvelope) -> None:
        """Accept the first calls, refuse the next ones, then record every event.

        Args:
            envelope (EventEnvelope): The event to publish.

        Raises:
            SEOutboxPublishError: If this call is one of the refused ones.
        """
        self.calls += 1
        if self.first_accepted < self.calls <= self.first_accepted + self.refusals:
            raise SEOutboxPublishError("The bus refused the event on purpose.")
        super().publish(envelope)
