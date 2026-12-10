from __future__ import annotations

import threading
from logging import Logger
from typing import List, Optional

import sqlalchemy

from erp_models.events.envelope import EventEnvelope
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


class ThreadRecordingOutbox(PostgresOutboxStore):
    """A PostgreSQL outbox store that records the thread of each envelope it adds.

    Attributes:
        thread_ids (List[int]): The identifier of the thread of each call to ``add``.
    """

    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None:
        """Create the store, with no thread recorded yet.

        Args:
            database_url (str): The SQLAlchemy URL of the database.
            schema (str): The schema that holds the outbox table.
            logger (Optional[Logger]): Logger to use. A logger named after the module is created when it is ``None``.
        """
        super().__init__(database_url, schema, logger)
        self.thread_ids: List[int] = []

    def add(self, connection: sqlalchemy.Connection, envelope: EventEnvelope) -> None:
        """Record the current thread, then add the envelope as the store does.

        Args:
            connection (sqlalchemy.Connection): The connection of the write.
            envelope (EventEnvelope): The envelope to add.
        """
        self.thread_ids.append(threading.get_ident())
        super().add(connection, envelope)
