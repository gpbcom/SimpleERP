from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, Integer, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestBudgetTable(TableBase):
    """The budget set on a request now.

    Attributes:
        request_number (int): The request.
        amount_eur (Decimal): The amount of the budget in euros.
        set_by (str): Who set it.
        set_at (datetime): When it was set.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "request_budget"
    __table_args__ = (
        CheckConstraint("request_number >= 1", name="request_budget_request_number_check"),
        CheckConstraint("amount_eur >= 0.01", name="request_budget_amount_eur_check"),
        CheckConstraint(
            "char_length(set_by) BETWEEN 1 AND 128 AND set_by !~ '[[:space:]]'", name="request_budget_set_by_check"
        ),
        {"schema": "devops"},
    )

    request_number: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    amount_eur: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    set_by: Mapped[str] = mapped_column(Text, nullable=False)
    set_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
