from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional

# Third-party imports
from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    Identity,
    Index,
    PrimaryKeyConstraint,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class OutboxEventTable(TableBase):
    """The table ``outbox_event``, the events a service published, waiting or published.

    Attributes:
        SCHEMA (ClassVar[str]): The placeholder schema, which each service translates to its own.
        sequence (int): The order of writing, given by the database.
        event_id (str): The identifier of the event.
        event_type (str): The type of the event, 1 character or more.
        company_id (str): The company of the event.
        occurred_at (datetime): When the event happened.
        published_at (Optional[datetime]): When the event was published, empty until then.

    Notes:
        - **The payload of an event is in ``outbox_event_value``**, one typed row per value, and never as JSON.
        - Each service translates ``outbox`` with ``schema_translate_map={"outbox": <schema>}``.
    """

    SCHEMA: ClassVar[str] = "outbox"
    __tablename__ = "outbox_event"
    __table_args__ = (
        PrimaryKeyConstraint("sequence", name="outbox_event_pkey"),
        UniqueConstraint("event_id", name="outbox_event_event_id_key"),
        CheckConstraint("char_length(event_type) >= 1", name="ck_outbox_event_event_type"),
        Index("ix_outbox_event_waiting", "sequence", postgresql_where=text("published_at IS NULL")),
        Index("ix_outbox_event_published_at", "published_at", postgresql_where=text("published_at IS NOT NULL")),
        {"schema": SCHEMA},
    )

    sequence: Mapped[int] = mapped_column(BigInteger, Identity(always=True))
    event_id: Mapped[str] = mapped_column(Text, nullable=False)
    event_type: Mapped[str] = mapped_column(Text, nullable=False)
    company_id: Mapped[str] = mapped_column(Text, nullable=False)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    published_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
