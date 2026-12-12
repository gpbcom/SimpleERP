from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional
from uuid import UUID

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Index, Integer, PrimaryKeyConstraint, Text, Uuid
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestWebhookTable(TableBase):
    """One change of status told to the reporting company's webhook.

    Attributes:
        __tablename__ (str): The table ``request_webhook`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        id (UUID): The identifier.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        event (str): The event told.
        status (str): The status.
        release (str): The release that ships the ticket, like ``3.4.0``.
        reason (str): Why the status is what it is.
        occurred_at (datetime): When the change happened.
    """

    __tablename__ = "request_webhook"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="request_webhook_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_webhook_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_webhook_company_id_check"),
        CheckConstraint("event IN ('request-status-changed')", name="request_webhook_event_check"),
        CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')", name="request_webhook_status_check"
        ),
        CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="request_webhook_release_check"),
        CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="request_webhook_reason_check"),
        Index("ix_request_webhook_ticket_number_occurred_at", "ticket_number", "occurred_at"),
        Index("ix_request_webhook_company_id", "company_id"),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=sql_text("uuidv7()"))
    ticket_number: Mapped[int] = mapped_column(Integer)
    company_id: Mapped[str] = mapped_column(Text)
    event: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Text)
    release: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
