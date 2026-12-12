from __future__ import annotations

# Standard library imports
from datetime import datetime

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Index, Integer, PrimaryKeyConstraint, Text
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestVoteTable(TableBase):
    """Where a company's vote on a request stands.

    Attributes:
        __tablename__ (str): The table ``request_vote`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        state (str): Whether the vote counts.
        voted_at (datetime): When the vote last changed.
    """

    __tablename__ = "request_vote"
    __table_args__ = (
        PrimaryKeyConstraint("ticket_number", "company_id", name="request_vote_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"], ["devops.user_ticket.number"], name="request_vote_ticket_number_fkey", ondelete="CASCADE"
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_vote_company_id_check"),
        CheckConstraint("state IN ('counted', 'withdrawn')", name="request_vote_state_check"),
        Index(
            "ix_request_vote_ticket_number_voted_at_counted",
            "ticket_number",
            "voted_at",
            postgresql_where=sql_text("state = 'counted'"),
        ),
        Index("ix_request_vote_company_id_voted_at_ticket_number", "company_id", "voted_at", "ticket_number"),
        {"schema": "devops"},
    )

    ticket_number: Mapped[int] = mapped_column(Integer, primary_key=True)
    company_id: Mapped[str] = mapped_column(Text, primary_key=True)
    state: Mapped[str] = mapped_column(Text)
    voted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
