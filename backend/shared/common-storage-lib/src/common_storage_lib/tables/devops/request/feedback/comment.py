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


class RequestCommentTable(TableBase):
    """One comment that a company leaves on its own request.

    Attributes:
        __tablename__ (str): The table ``request_comment`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        id (UUID): The identifier.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        text (str): The comment, which may hold personal data.
        created_at (datetime): When the comment was left.
    """

    __tablename__ = "request_comment"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="request_comment_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_comment_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_comment_company_id_check"),
        CheckConstraint("char_length(text) BETWEEN 1 AND 2000", name="request_comment_text_check"),
        Index("ix_request_comment_ticket_number_company_id_created_at", "ticket_number", "company_id", "created_at"),
        Index("ix_request_comment_company_id", "company_id"),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=sql_text("uuidv7()"))
    ticket_number: Mapped[int] = mapped_column(Integer)
    company_id: Mapped[str] = mapped_column(Text)
    text: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
