from __future__ import annotations

# Standard library imports
from hashlib import sha256
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# Third-party imports
import sqlalchemy
from sqlalchemy import BigInteger, Engine, any_, bindparam, cast, delete, func, insert, select, update
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.engine import URL, make_url
from sqlalchemy.exc import SQLAlchemyError

# First-party imports
from erp_models.events.envelope import EventEnvelope
from erp_models.exceptions.errors import SEOutboxStoreError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.times.utc_timestamp import UtcTimestamp
from erp_outbox.storage.outbox import OutboxStore
from erp_outbox.storage.outbox_event.outbox_event import OutboxEvent
from erp_outbox.storage.outbox_event.outbox_event_table import OutboxEventTable


class PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):
    """The outbox kept in the table ``outbox_event`` of one schema of a PostgreSQL database.

    Attributes:
        DRIVER (str): The SQLAlchemy driver name, psycopg 3.
        ISOLATION_LEVEL (str): The isolation level of every connection.
        engine (sqlalchemy.Engine): The pooled engine, which opens no connection before ``connect``.
        schema (str): The schema of the service that owns the table.
        outbox (OutboxEventTable): The table.
        lock_key (int): The signed 64-bit key of the relay lock of this schema.
        create_key (int): The signed 64-bit key of the lock that serialises ``create_table``.
        logger (Logger): Logger instance.

    Notes:
        - **The URL is never kept nor logged, and a malformed one is refused without its cause**, for its password.
        - ``hide_parameters`` keeps the payload of an event out of the text of a SQLAlchemy error.
        - **The isolation level is READ COMMITTED**: the batch of the relay is read in a snapshot taken after its lock.
        - The statements are SQLAlchemy expressions, never text.
        - ``prepare_threshold`` is ``None`` because a pooler in transaction mode may stand before PostgreSQL.
    """

    DRIVER: ClassVar[str] = "postgresql+psycopg"
    ISOLATION_LEVEL: ClassVar[str] = "READ COMMITTED"

    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None:
        """Build the pooled engine, without connecting.

        Args:
            database_url (str): The URL, ``postgresql://`` or ``postgresql+psycopg://``.
            schema (str): The schema of the service that owns the table.
            logger (Optional[Logger]): Logger instance.

        Raises:
            SEOutboxStoreError: When the URL is malformed or is not a PostgreSQL one.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.schema = schema
        self.outbox = OutboxEventTable(schema)
        self.lock_key = self._key("relay")
        self.create_key = self._key("create")
        url: Optional[URL] = None
        try:
            url = make_url(database_url)
        except (SQLAlchemyError, ValueError) as error:
            self.logger.debug("The outbox database URL was refused: %s.", type(error).__name__)
        if url is None:
            self.logger.error("Cannot read the outbox database URL: it is malformed.")
            raise SEOutboxStoreError("Cannot read the outbox database URL: it is malformed.")
        if url.get_backend_name() != "postgresql":
            self.logger.error("The outbox database URL is not a PostgreSQL one.")
            raise SEOutboxStoreError("The outbox database URL is not a PostgreSQL one.")
        try:
            self.engine: Engine = sqlalchemy.create_engine(
                url.set(drivername=self.DRIVER),
                pool_pre_ping=True,
                hide_parameters=True,
                isolation_level=self.ISOLATION_LEVEL,
                connect_args={"prepare_threshold": None},
            )
        except SQLAlchemyError as error:
            self.logger.error("Cannot build the outbox engine: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot build the outbox engine.") from error
        self.logger.debug("Built the outbox engine of schema %s.", schema)

    ############################
    # Internal Helpers Methods #
    ############################

    def _key(self, purpose: str) -> int:
        """Compute a signed 64-bit advisory lock key, the same in every process.

        Args:
            purpose (str): What the lock is for.

        Returns:
            int: The first eight bytes of a SHA-256 of the purpose, the schema and the table, as a signed number.
        """
        digest = sha256(f"{purpose}:{self.schema}.{OutboxEventTable.NAME}".encode()).digest()
        key = int.from_bytes(digest[:8], "big", signed=True)
        self.logger.debug("Computed the %s lock key of schema %s.", purpose, self.schema)
        return key

    ############################
    # Publicly Exposed Methods #
    ############################

    def connect(self) -> sqlalchemy.Connection:
        """Take a pooled connection whose transactions the caller commits.

        Returns:
            sqlalchemy.Connection: The connection, to give back through ``disconnect``.

        Raises:
            SEOutboxStoreError: When the database cannot be reached.
        """
        try:
            connection = self.engine.connect()
        except SQLAlchemyError as error:
            self.logger.error("Cannot open the outbox connection: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot open the outbox connection.") from error
        self.logger.debug("Opened an outbox connection.")
        return connection

    def disconnect(self, connection: sqlalchemy.Connection) -> None:
        """Drop what was not committed and give the connection back to the pool, without ever raising.

        Args:
            connection (sqlalchemy.Connection): The connection to release.
        """
        try:
            connection.close()
        except SQLAlchemyError as error:
            self.logger.warning("Cannot release the outbox connection: %s.", type(error).__name__)
            return
        self.logger.debug("Released an outbox connection.")

    def close(self) -> None:
        """Release the pool."""
        self.engine.dispose()
        self.logger.debug("Released the outbox pool of schema %s.", self.schema)

    def create_table(self, connection: sqlalchemy.Connection) -> None:
        """Create the table and its indexes when missing, and commit.

        Args:
            connection (sqlalchemy.Connection): The connection to create them with.

        Raises:
            SEOutboxStoreError: When the database refuses, for instance when the schema does not exist.

        Notes:
            - A waiting advisory lock of the transaction serialises two relays that start at once.
            - The schema is never created: a service owns its schema.
            - A limited database user whose table already exists only reads the catalogue.
        """
        try:
            connection.execute(select(func.pg_advisory_xact_lock(cast(self.create_key, BigInteger))))
            self.outbox.metadata.create_all(connection, checkfirst=True)
            connection.commit()
        except SQLAlchemyError as error:
            self.logger.error("Cannot create the outbox table: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot create the outbox table.") from error
        self.logger.debug("The outbox table of schema %s is ready.", self.schema)

    def add(self, connection: sqlalchemy.Connection, envelope: EventEnvelope) -> None:
        """Write one event inside the caller's open transaction, without committing or rolling back.

        Args:
            connection (sqlalchemy.Connection): The connection of the caller's transaction.
            envelope (EventEnvelope): The event to keep.

        Raises:
            SEOutboxStoreError: When the identifier already exists or the write fails.

        Notes:
            - It works on any synchronous connection, so that an asynchronous service calls
              ``await connection.run_sync(store.add, envelope)``.
            - **After a refused add, PostgreSQL only accepts a rollback** of the transaction.
            - **A payload is never logged.**
        """
        event_id = envelope.event_id.value
        statement = insert(self.outbox.table).values(
            event_id=event_id,
            event_type=envelope.event_type,
            company_id=envelope.company_id.value,
            occurred_at=envelope.occurred_at.instant,
            payload=envelope.payload,
        )
        try:
            connection.execute(statement)
        except SQLAlchemyError as error:
            self.logger.error("Cannot add event %s: %s.", event_id, type(error).__name__)
            raise SEOutboxStoreError(f"Cannot add event {event_id}.") from error
        self.logger.debug("Added event %s to the caller's transaction.", event_id)

    def lock(self, connection: sqlalchemy.Connection) -> bool:
        """Take the relay lock of this schema until the end of the transaction, without waiting.

        Args:
            connection (sqlalchemy.Connection): The connection whose transaction holds the lock.

        Returns:
            bool: ``True`` when the lock is held, ``False`` when another connection holds it.

        Raises:
            SEOutboxStoreError: When the database refuses.
        """
        try:
            taken = connection.execute(select(func.pg_try_advisory_xact_lock(cast(self.lock_key, BigInteger))))
            held = bool(taken.scalar_one())
        except SQLAlchemyError as error:
            self.logger.error("Cannot take the outbox lock: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot take the outbox lock.") from error
        self.logger.debug("The outbox lock of schema %s is held: %s.", self.schema, held)
        return held

    def pending(self, connection: sqlalchemy.Connection, limit: int) -> List[OutboxEvent]:
        """Read at most ``limit`` waiting events, by sequence.

        Args:
            connection (sqlalchemy.Connection): The connection to read with.
            limit (int): The most events to read.

        Returns:
            List[OutboxEvent]: The waiting events, in write order.

        Raises:
            SEOutboxStoreError: When the table cannot be read.
        """
        table = self.outbox.table
        statement = (
            select(
                table.c.sequence,
                table.c.event_id,
                table.c.event_type,
                table.c.company_id,
                table.c.occurred_at,
                table.c.payload,
            )
            .where(table.c.published_at.is_(None))
            .order_by(table.c.sequence)
            .limit(limit)
        )
        try:
            rows = connection.execute(statement).all()
        except SQLAlchemyError as error:
            self.logger.error("Cannot read the pending events: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot read the pending events.") from error
        self.logger.debug("Read %d pending events.", len(rows))
        return [
            OutboxEvent(
                sequence=row.sequence,
                envelope=EventEnvelope(
                    event_id=RecordId(value=row.event_id),
                    event_type=row.event_type,
                    company_id=CompanyId(value=row.company_id),
                    occurred_at=UtcTimestamp(instant=row.occurred_at),
                    payload=row.payload,
                ),
            )
            for row in rows
        ]

    def mark_published(self, connection: sqlalchemy.Connection, sequences: List[int]) -> None:
        """Mark exactly these waiting events as published, in one statement, without committing.

        Args:
            connection (sqlalchemy.Connection): The connection to write with.
            sequences (List[int]): The sequences of the events.

        Raises:
            SEOutboxStoreError: When one of them is unknown or already published, or the write fails.

        Notes:
            - **Never mark a range up to the last sequence**: a transaction with a lower sequence may commit later,
              and its event would be lost.
            - ``published_at`` is the clock of the database.
        """
        table = self.outbox.table
        statement = (
            update(table)
            .where(table.c.sequence == any_(bindparam("sequences", sequences, type_=ARRAY(BigInteger))))
            .where(table.c.published_at.is_(None))
            .values(published_at=func.now())
        )
        try:
            marked = connection.execute(statement).rowcount
        except SQLAlchemyError as error:
            self.logger.error("Cannot mark the events as published: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot mark the events as published.") from error
        if marked != len(sequences):
            self.logger.error("Cannot mark the events: %d of %d were waiting.", marked, len(sequences))
            raise SEOutboxStoreError(f"Cannot mark the events: {marked} of {len(sequences)} were waiting.")
        self.logger.debug("Marked %d events as published.", marked)

    def delete_published(self, connection: sqlalchemy.Connection, retention_days: int) -> int:
        """Delete the events published more than ``retention_days`` days ago, without committing.

        Args:
            connection (sqlalchemy.Connection): The connection to write with.
            retention_days (int): How many days a published event is kept.

        Returns:
            int: The number of events deleted.

        Raises:
            SEOutboxStoreError: When the write fails.

        Notes:
            - The age is read on the clock of the database.
        """
        table = self.outbox.table
        statement = delete(table).where(
            table.c.published_at.is_not(None),
            table.c.published_at < func.now() - func.make_interval(0, 0, 0, retention_days),
        )
        try:
            deleted = connection.execute(statement).rowcount
        except SQLAlchemyError as error:
            self.logger.error("Cannot delete the published events: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot delete the published events.") from error
        self.logger.debug("Deleted %d published events.", deleted)
        return deleted

    def commit(self, connection: sqlalchemy.Connection) -> None:
        """Commit the transaction of the connection.

        Args:
            connection (sqlalchemy.Connection): The connection to commit.

        Raises:
            SEOutboxStoreError: When the database refuses the commit.
        """
        try:
            connection.commit()
        except SQLAlchemyError as error:
            self.logger.error("Cannot commit the outbox transaction: %s.", type(error).__name__)
            raise SEOutboxStoreError("Cannot commit the outbox transaction.") from error
        self.logger.debug("Committed the outbox transaction.")
