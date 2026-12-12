from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional

# Third-party imports
from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    Index,
    Integer,
    PrimaryKeyConstraint,
    Text,
    UniqueConstraint,
    desc,
)
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class UserTicketTable(TableBase):
    """One USER ticket of GitHub, with the status its reporters see now.

    Attributes:
        __tablename__ (str): The table ``user_ticket`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        number (int): GitHub's issue number.
        github_id (int): GitHub's own id of the issue.
        title (str): The title of the ticket.
        status (str): The status its reporters see now.
        release (str): The release that ships the ticket, like ``3.4.0``.
        reason (str): Why the status is what it is.
        status_changed_at (datetime): When the status last changed, empty until the first change.
    """

    __tablename__ = "user_ticket"
    __table_args__ = (
        PrimaryKeyConstraint("number", name="user_ticket_pkey"),
        UniqueConstraint("github_id", name="user_ticket_github_id_key"),
        CheckConstraint("number >= 1", name="user_ticket_number_check"),
        CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="user_ticket_title_check"),
        CheckConstraint(
            "status IN ('received', 'studied', 'planned', 'shipped', 'declined')", name="user_ticket_status_check"
        ),
        CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="user_ticket_release_check"),
        CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="user_ticket_reason_check"),
        Index("ix_user_ticket_status_status_changed_at_number", "status", desc("status_changed_at"), "number"),
        Index("ix_user_ticket_release_planned", "release", postgresql_where=sql_text("status = 'planned'")),
        {"schema": "devops"},
    )

    number: Mapped[int] = mapped_column(Integer, primary_key=True)
    github_id: Mapped[int] = mapped_column(BigInteger)
    title: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(Text, server_default=sql_text("'received'"))
    release: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status_changed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
