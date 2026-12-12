from __future__ import annotations

# Standard library imports
from datetime import datetime

# Third-party imports
from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKeyConstraint,
    Index,
    Integer,
    PrimaryKeyConstraint,
    SmallInteger,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestRatingTable(TableBase):
    """The rating a company gives to a shipped request, a new one replacing the last.

    Attributes:
        __tablename__ (str): The table ``request_rating`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        rating (int): The rating, from 1 to 5.
        rated_at (datetime): When the rating was given.
    """

    __tablename__ = "request_rating"
    __table_args__ = (
        PrimaryKeyConstraint("ticket_number", "company_id", name="request_rating_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_rating_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_rating_company_id_check"),
        CheckConstraint("rating BETWEEN 1 AND 5", name="request_rating_rating_check"),
        Index("ix_request_rating_company_id", "company_id"),
        {"schema": "devops"},
    )

    ticket_number: Mapped[int] = mapped_column(Integer, primary_key=True)
    company_id: Mapped[str] = mapped_column(Text, primary_key=True)
    rating: Mapped[int] = mapped_column(SmallInteger)
    rated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
