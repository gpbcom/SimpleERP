from __future__ import annotations

# Standard library imports
from datetime import datetime

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Index, Integer, PrimaryKeyConstraint, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestOfferChoiceTable(TableBase):
    """What a company answered, once, to the offer of the feature factory.

    Attributes:
        __tablename__ (str): The table ``request_offer_choice`` of the schema ``devops``.
        __table_args__ (tuple): The keys, the checks and the indexes of the table, and its schema.
        ticket_number (int): The number of the USER ticket.
        company_id (str): The company.
        choice (str): The answer.
        chosen_at (datetime): When the company answered.
    """

    __tablename__ = "request_offer_choice"
    __table_args__ = (
        PrimaryKeyConstraint("ticket_number", "company_id", name="request_offer_choice_pkey"),
        ForeignKeyConstraint(
            ["ticket_number"],
            ["devops.user_ticket.number"],
            name="request_offer_choice_ticket_number_fkey",
            ondelete="CASCADE",
        ),
        CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="request_offer_choice_company_id_check"),
        CheckConstraint("choice IN ('accepted', 'declined')", name="request_offer_choice_choice_check"),
        Index("ix_request_offer_choice_company_id", "company_id"),
        {"schema": "devops"},
    )

    ticket_number: Mapped[int] = mapped_column(Integer, primary_key=True)
    company_id: Mapped[str] = mapped_column(Text, primary_key=True)
    choice: Mapped[str] = mapped_column(Text)
    chosen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
