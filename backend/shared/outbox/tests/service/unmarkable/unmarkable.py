from __future__ import annotations

from typing import List

from sqlalchemy import Connection

from erp_models.exceptions.errors import SEOutboxStoreError
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class UnmarkableStore(PostgresOutboxStore):
    """A store that cannot mark an event, as after a stop between the publish and its mark."""

    def mark_published(self, connection: Connection, sequences: List[int]) -> None:
        """Refuse to mark the events.

        Args:
            connection (Connection): The connection of the call.
            sequences (List[int]): The sequence numbers of the events to mark.

        Raises:
            SEOutboxStoreError: Always.
        """
        raise SEOutboxStoreError("The process stopped before the events were marked.")
