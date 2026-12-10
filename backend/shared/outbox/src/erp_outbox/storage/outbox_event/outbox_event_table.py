from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Column,
    DateTime,
    Identity,
    Index,
    MetaData,
    Table,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB


class OutboxEventTable:
    """The SQLAlchemy table ``outbox_event`` of one service's schema.

    Attributes:
        NAME (str): The name of the table.
        schema (str): The schema of the service that owns the table.
        metadata (sqlalchemy.MetaData): The metadata, holding this table only.
        table (sqlalchemy.Table): The table ``<schema>.outbox_event``.

    Notes:
        - The class creates no schema: a service owns its schema.
    """

    NAME: ClassVar[str] = "outbox_event"

    def __init__(self, schema: str) -> None:
        """Build the metadata and the table of one schema.

        Args:
            schema (str): The schema of the service that owns the table.
        """
        self.schema = schema
        self.metadata = MetaData(schema=schema)
        self.table = Table(
            self.NAME,
            self.metadata,
            Column("sequence", BigInteger, Identity(always=True), primary_key=True),
            Column("event_id", Text, nullable=False),
            Column("event_type", Text, nullable=False),
            Column("company_id", Text, nullable=False),
            Column("occurred_at", DateTime(timezone=True), nullable=False),
            Column("payload", JSONB, nullable=False),
            Column("published_at", DateTime(timezone=True), nullable=True),
            UniqueConstraint("event_id", name="outbox_event_event_id_key"),
            CheckConstraint("char_length(event_type) >= 1", name="ck_outbox_event_event_type"),
            CheckConstraint("jsonb_typeof(payload) = 'object'", name="ck_outbox_event_payload"),
            Index("ix_outbox_event_waiting", "sequence", postgresql_where=text("published_at IS NULL")),
            Index(
                "ix_outbox_event_published_at",
                "published_at",
                postgresql_where=text("published_at IS NOT NULL"),
            ),
        )
        self.table.primary_key.name = "outbox_event_pkey"
