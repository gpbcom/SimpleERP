from __future__ import annotations

# Standard library imports
from datetime import datetime
from uuid import UUID

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Index, Integer, PrimaryKeyConstraint, Text, Uuid
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestVoteHistoryTable(TableBase):
    """Every vote and every withdrawal.

    Attributes:
        __tablename__ (str): The table ``request_vote_history`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        id (UUID): The identifier.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        state (str): Whether the vote counted.
        voted_at (datetime): When the vote was cast or withdrawn.
    """

    __tablename__ = "request_vote_history"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="request_vote_history_pkey"),
        ForeignKeyConstraint(
            ["ticket_number", "company_id"],
            ["devops.request_vote.ticket_number", "devops.request_vote.company_id"],
            name="request_vote_history_ticket_number_company_id_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_vote_history_company_id_check"),
        CheckConstraint("state IN ('counted', 'withdrawn')", name="request_vote_history_state_check"),
        Index("ix_request_vote_history_ticket_number_company_id_voted_at", "ticket_number", "company_id", "voted_at"),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=sql_text("uuidv7()"))
    ticket_number: Mapped[int] = mapped_column(Integer)
    company_id: Mapped[str] = mapped_column(Text)
    state: Mapped[str] = mapped_column(Text)
    voted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
