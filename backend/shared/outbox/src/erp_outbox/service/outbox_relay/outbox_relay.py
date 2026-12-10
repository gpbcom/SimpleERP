from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import ClassVar, List, Optional

# First-party imports
from erp_lifecycle.runnables.runnable import Runnable
from erp_models.exceptions.errors import SEOutboxPublishError, SEOutboxStoreError
from erp_outbox.storage.outbox import OutboxStore
from erp_outbox.storage.publisher.publisher import Publisher


class OutboxRelay[ConnectionT](Runnable):
    """Publish the events written to the outbox, at least once and in order, one batch per run.

    Attributes:
        BATCH_SIZE (int): The default most events published in one run.
        RETENTION_DAYS (int): The default days a published event is kept.
        store (OutboxStore[ConnectionT]): Where the events wait to be published.
        publisher (Publisher): The adapter the events are published through.
        batch_size (int): The most events published in one run.
        retention_days (int): How many days a published event is kept.
        connection (Optional[ConnectionT]): The open connection, ``None`` until ``initialize()`` and after ``close()``.
        published_count (int): The events published, marked and committed by ``run()``.
        deleted_count (int): The old published events deleted by ``run()``.
        logger (Logger): Logger instance.

    Notes:
        - **One relay at a time publishes**: a relay that cannot take the lock of the store returns at once, with
          nothing read or deleted.
        - **The order is kept**: a refused publish stops the batch, so that later events never overtake the refused one.
        - **Delivery is at least once.** An event is marked only after the publisher returned, and the marks of a
          batch are committed together. When a relay fails before the commit, the events of its whole batch may leave
          again, so consumers must tolerate a duplicate, identified by the ``event_id`` of the envelope.
        - The relay does not loop, retry or wait. The service schedules the runs, and runs another one when
          ``published_count`` reached ``batch_size``.
        - The deletion of old events is a transaction of its own, so that a failed deletion never undoes the marks.
    """

    BATCH_SIZE: ClassVar[int] = 1000
    RETENTION_DAYS: ClassVar[int] = 7

    def __init__(
        self,
        store: OutboxStore[ConnectionT],
        publisher: Publisher,
        batch_size: int = BATCH_SIZE,
        retention_days: int = RETENTION_DAYS,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the relay.

        Args:
            store (OutboxStore[ConnectionT]): Where the events wait to be published.
            publisher (Publisher): The adapter the events are published through.
            batch_size (int): The most events published in one run.
            retention_days (int): How many days a published event is kept.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.store = store
        self.publisher = publisher
        self.batch_size = batch_size
        self.retention_days = retention_days
        self.connection: Optional[ConnectionT] = None
        self.published_count = 0
        self.deleted_count = 0

    ############################
    # Internal Helpers Methods #
    ############################

    def _publish(self, connection: ConnectionT) -> Optional[List[int]]:
        """Publish one batch in order, and mark and commit what was published.

        Args:
            connection (ConnectionT): The connection holding the lock.

        Returns:
            Optional[List[int]]: The sequences published and committed, ``None`` when another relay holds the lock.

        Raises:
            SEOutboxStoreError: When the store refuses.
        """
        if not self.store.lock(connection):
            self.store.commit(connection)
            self.logger.info("Another relay holds the outbox lock: nothing to do.")
            return None
        events = self.store.pending(connection, self.batch_size)
        self.logger.debug("Found %d pending events.", len(events))
        published: List[int] = []
        for event in events:
            try:
                self.publisher.publish(event.envelope)
            except SEOutboxPublishError as error:
                self.logger.warning(
                    "Publisher refused event %s of type %s: %s. "  # noqa: E501
                    "Stopping the batch with %d events published.",
                    event.envelope.event_id,
                    event.envelope.event_type,
                    type(error).__name__,
                    len(published),
                )
                break
            published.append(event.sequence)
        if published:
            self.store.mark_published(connection, published)
        self.store.commit(connection)
        return published

    ############################
    # Publicly Exposed Methods #
    ############################

    def initialize(self) -> None:
        """Open the connection and create the outbox table when it is missing.

        Raises:
            SEOutboxStoreError: When the database cannot be opened or prepared.
        """
        self.logger.debug("Opening the outbox connection.")
        try:
            self.connection = self.store.connect()
            self.store.create_table(self.connection)
        except SEOutboxStoreError as error:
            self.logger.error("Failed to initialise the outbox relay: %s.", type(error).__name__)
            raise
        self.logger.debug("Opened the outbox connection.")

    def run(self) -> None:
        """Publish one batch of the pending events in write order, then delete the old published ones.

        Raises:
            SEOutboxStoreError: When the outbox cannot be read, marked or cleaned.
        """
        connection = self.connection
        if connection is None:
            self.logger.warning("The outbox relay ran before it was initialised.")
            return
        try:
            published = self._publish(connection)
            if published is None:
                return
            self.published_count += len(published)
            self.deleted_count += self.store.delete_published(connection, self.retention_days)
            self.store.commit(connection)
        except SEOutboxStoreError as error:
            self.logger.error("Failed to relay the outbox events: %s.", type(error).__name__)
            raise
        self.logger.info(
            "Published %d events from the outbox and deleted %d old ones.", self.published_count, self.deleted_count
        )

    def close(self) -> None:
        """Release the connection when it is open, safely after a failed ``initialize()`` and when called twice."""
        connection = self.connection
        self.connection = None
        if connection is not None:
            self.store.disconnect(connection)
            self.logger.debug("Closed the outbox connection.")
