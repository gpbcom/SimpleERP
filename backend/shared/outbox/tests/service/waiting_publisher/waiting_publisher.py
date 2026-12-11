from __future__ import annotations

import threading
from logging import Logger
from typing import Optional

from erp_models.events.envelope import EventEnvelope
from erp_outbox.storage.recording_publisher.recording_publisher import RecordingPublisher


class WaitingPublisher(RecordingPublisher):
    """A publisher that records like ``RecordingPublisher`` but holds its first publish until it is released.

    Attributes:
        release (threading.Event): The event the first publish waits on.
        timeout_s (float): The longest the first publish waits.
        entered (threading.Event): Set when the first publish has started.
        first_call (threading.Lock): Guards the first-call flag.
        waited (bool): Whether the first publish has been reached.
    """

    def __init__(self, release: threading.Event, timeout_s: float = 10.0, logger: Optional[Logger] = None) -> None:
        """Create the publisher.

        Args:
            release (threading.Event): The event the first publish waits on.
            timeout_s (float): The longest the first publish waits, so that a failing test never hangs.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.release = release
        self.timeout_s = timeout_s
        self.entered = threading.Event()
        self.first_call = threading.Lock()
        self.waited = False

    def publish(self, envelope: EventEnvelope) -> None:
        """Wait to be released on the first call, then record the event.

        Args:
            envelope (EventEnvelope): The event to publish.
        """
        with self.first_call:
            first = not self.waited
            self.waited = True
        if first:
            self.entered.set()
            self.release.wait(self.timeout_s)
        super().publish(envelope)
