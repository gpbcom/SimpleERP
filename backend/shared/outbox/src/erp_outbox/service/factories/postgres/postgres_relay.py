from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Optional

# First-party imports
from erp_outbox.service.factories.relay import RelayFactory
from erp_outbox.service.outbox_relay.outbox_relay import OutboxRelay
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore
from erp_outbox.storage.publisher.publisher import Publisher


class PostgresRelayFactory(RelayFactory):
    """Build relays that read the outbox of a schema of a PostgreSQL database.

    Attributes:
        store (PostgresOutboxStore): The one store of every relay of the factory, so that its pool is shared.
        publisher (Publisher): The adapter every relay publishes through.
        batch_size (int): The most events a relay publishes in one run.
        retention_days (int): How many days a relay keeps a published event.
        logger (Logger): Logger instance.

    Notes:
        - The factory builds the store, so it owns it: the caller closes ``store`` when the factory is done.
        - The URL is never kept nor logged.
    """

    def __init__(
        self,
        database_url: str,
        schema: str,
        publisher: Publisher,
        batch_size: int = OutboxRelay.BATCH_SIZE,
        retention_days: int = OutboxRelay.RETENTION_DAYS,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the factory and its store.

        Args:
            database_url (str): The URL of the database.
            schema (str): The schema of the service that owns the outbox.
            publisher (Publisher): The adapter every relay publishes through.
            batch_size (int): The most events a relay publishes in one run.
            retention_days (int): How many days a relay keeps a published event.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.store = PostgresOutboxStore(database_url, schema)
        self.publisher = publisher
        self.batch_size = batch_size
        self.retention_days = retention_days

    ############################
    # Publicly Exposed Methods #
    ############################

    def create(self) -> OutboxRelay:
        """Build a new relay on the shared store.

        Returns:
            OutboxRelay: A new relay, not yet initialised.
        """
        self.logger.debug("Creating an outbox relay.")
        return OutboxRelay(self.store, self.publisher, self.batch_size, self.retention_days)
