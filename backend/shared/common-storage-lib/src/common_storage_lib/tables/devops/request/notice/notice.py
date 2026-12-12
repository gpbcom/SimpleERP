from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional
from uuid import UUID

# Third-party imports
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKeyConstraint,
    Index,
    Integer,
    PrimaryKeyConstraint,
    Text,
    Uuid,
)
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestNoticeTable(TableBase):
    """One message to a reporter or to a company that voted.

    Attributes:
        __tablename__ (str): The table ``request_notice`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        id (UUID): The identifier.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        reporter (str): The reporter, personal data, empty for a company that voted.
        channel (str): How the message was sent.
        kind (str): What the message tells.
        status (str): The status.
        release (str): The release that ships the ticket, like ``3.4.0``.
        reason (str): Why the status is what it is.
        text (str): The text of the message.
        ai_disclosed (bool): Whether the message says that an AI wrote it.
        factory_link (str): The link to the feature factory.
        created_at (datetime): When the message was made.
    """

    __tablename__ = "request_notice"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="request_notice_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_notice_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_notice_company_id_check"),
        CheckConstraint("char_length(reporter) >= 1", name="request_notice_reporter_check"),
        CheckConstraint("channel IN ('app', 'email')", name="request_notice_channel_check"),
        CheckConstraint(
            "kind IN ('factory-offer', 'shipped', 'status-changed', 'studied-again')", name="request_notice_kind_check"
        ),
        CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')", name="request_notice_status_check"
        ),
        CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="request_notice_release_check"),
        CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="request_notice_reason_check"),
        CheckConstraint("char_length(text) BETWEEN 1 AND 2000", name="request_notice_text_check"),
        CheckConstraint("char_length(factory_link) >= 1", name="request_notice_factory_link_check"),
        Index("ix_request_notice_company_id_channel_created_at_id", "company_id", "channel", "created_at", "id"),
        Index(
            "ix_request_notice_ticket_number_company_id_kind_created_at",
            "ticket_number",
            "company_id",
            "kind",
            "created_at",
        ),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=sql_text("uuidv7()"))
    ticket_number: Mapped[int] = mapped_column(Integer)
    company_id: Mapped[str] = mapped_column(Text)
    reporter: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    channel: Mapped[str] = mapped_column(Text)
    kind: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text)
    release: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    text: Mapped[str] = mapped_column(Text)
    ai_disclosed: Mapped[bool] = mapped_column(Boolean, server_default=sql_text("true"))
    factory_link: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
