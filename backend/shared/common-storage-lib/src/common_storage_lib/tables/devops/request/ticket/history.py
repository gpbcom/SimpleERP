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


class UserTicketHistoryTable(TableBase):
    """Every status a ticket has had, the current one included.

    Attributes:
        __tablename__ (str): The table ``user_ticket_history`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        id (UUID): The identifier.
        ticket_number (int): The number of the USER ticket.
        status (str): The status.
        release (str): The release that ships the ticket, like ``3.4.0``.
        reason (str): Why the status is what it is.
        title (str): The title of the ticket then.
        changed_at (datetime): When the ticket took this status.
    """

    __tablename__ = "user_ticket_history"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="user_ticket_history_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="user_ticket_history_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')",
            name="user_ticket_history_status_check",
        ),
        CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="user_ticket_history_release_check"),
        CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="user_ticket_history_reason_check"),
        CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="user_ticket_history_title_check"),
        Index("ix_user_ticket_history_ticket_number_changed_at", "ticket_number", "changed_at"),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=sql_text("uuidv7()"))
    ticket_number: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(Text)
    release: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    title: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
