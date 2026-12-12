from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal
from uuid import UUID

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Index, Integer, Numeric, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class RequestBudgetHistoryTable(TableBase):
    """Every budget a request has had, the current one included.

    Attributes:
        id (UUID): The version.
        request_number (int): The request.
        amount_eur (Decimal): The amount of the budget in euros.
        set_by (str): Who set it.
        set_at (datetime): When it was set.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "request_budget_history"
    __table_args__ = (
        CheckConstraint("amount_eur >= 0.01", name="request_budget_history_amount_eur_check"),
        CheckConstraint(
            "char_length(set_by) BETWEEN 1 AND 128 AND set_by !~ '[[:space:]]'",
            name="request_budget_history_set_by_check",
        ),
        ForeignKeyConstraint(["request_number"], ["devops.request_budget.request_number"]),
        Index("request_budget_history_idx", "request_number", "set_at", "id"),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, nullable=False, server_default=text("uuidv7()"))
    request_number: Mapped[int] = mapped_column(Integer, nullable=False)
    amount_eur: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    set_by: Mapped[str] = mapped_column(Text, nullable=False)
    set_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
