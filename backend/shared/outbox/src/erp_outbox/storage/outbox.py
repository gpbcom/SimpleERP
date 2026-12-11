from __future__ import annotations

# Standard library imports
from abc import ABC, abstractmethod
from typing import List

# First-party imports
from erp_models.events.envelope import EventEnvelope
from erp_outbox.storage.outbox_event.outbox_event import OutboxEvent


class OutboxStore[ConnectionT](ABC):
    """Where a service keeps the events it has to publish, until they are published.

    Notes:
        - **The change and its event share the caller's transaction.** ``add`` never commits or rolls back, so a
          rollback drops the change and its event, and a commit keeps both.
        - Only ``create_table`` and ``commit`` commit.
        - The class is generic over the connection type of the database it stores into.
    """

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def connect(self) -> ConnectionT:
        """Open a connection to the database.

        Returns:
            ConnectionT: A connection whose transactions the caller commits.
        """

    @abstractmethod
    def disconnect(self, connection: ConnectionT) -> None:
        """Drop what was not committed and release the connection, without ever raising.

        Args:
            connection (ConnectionT): The connection to release.
        """

    @abstractmethod
    def create_table(self, connection: ConnectionT) -> None:
        """Create the outbox table when it does not exist yet, and commit.

        Args:
            connection (ConnectionT): The connection to create it with.
        """

    @abstractmethod
    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None:
        """Write one event inside the caller's open transaction, without committing or rolling back.

        Args:
            connection (ConnectionT): The connection of the caller's transaction.
            envelope (EventEnvelope): The event to keep.
        """

    @abstractmethod
    def lock(self, connection: ConnectionT) -> bool:
        """Take the relay lock until the end of the transaction, without waiting.

        Args:
            connection (ConnectionT): The connection whose transaction holds the lock.

        Returns:
            bool: ``True`` when the lock is held, ``False`` when another connection holds it.
        """

    @abstractmethod
    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]:
        """Read the events not published yet.

        Args:
            connection (ConnectionT): The connection to read with.
            limit (int): The most events to read.

        Returns:
            List[OutboxEvent]: At most ``limit`` unpublished events, in write order.
        """

    @abstractmethod
    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None:
        """Mark exactly these events as published, without committing.

        Args:
            connection (ConnectionT): The connection to write with.
            sequences (List[int]): The sequences of the events.
        """

    @abstractmethod
    def delete_published(self, connection: ConnectionT, retention_days: int) -> int:
        """Delete the events published more than ``retention_days`` days ago, without committing.

        Args:
            connection (ConnectionT): The connection to write with.
            retention_days (int): How many days a published event is kept.

        Returns:
            int: The number of events deleted.
        """

    @abstractmethod
    def commit(self, connection: ConnectionT) -> None:
        """Commit the transaction of the connection.

        Args:
            connection (ConnectionT): The connection to commit.
        """

    @abstractmethod
    def close(self) -> None:
        """Release what the store holds, such as a pool of connections."""
