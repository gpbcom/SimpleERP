from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Index, Integer, Numeric, SmallInteger, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class BudgetNoticeTable(TableBase):
    """One warning that a request neared or reached its budget.

    Attributes:
        request_number (int): The request.
        kind (str): The kind of notice.
        threshold_pct (int): The threshold in percent.
        amount_eur (Decimal): The amount of the budget in euros.
        spent_eur (Decimal): The amount spent in euros.
        raised_at (datetime): When it was raised.
        recipients (str): Who received it.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "budget_notice"
    __table_args__ = (
        CheckConstraint("kind IN ('reached', 'warning')", name="budget_notice_kind_check"),
        CheckConstraint("threshold_pct BETWEEN 1 AND 100", name="budget_notice_threshold_pct_check"),
        CheckConstraint("amount_eur >= 0.01", name="budget_notice_amount_eur_check"),
        CheckConstraint("spent_eur >= 0", name="budget_notice_spent_eur_check"),
        CheckConstraint("char_length(recipients) >= 1", name="budget_notice_recipients_check"),
        ForeignKeyConstraint(["request_number"], ["devops.request_budget.request_number"]),
        Index("budget_notice_raised_at_idx", "raised_at", "request_number", "kind", "threshold_pct", "amount_eur"),
        {"schema": "devops"},
    )

    request_number: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    kind: Mapped[str] = mapped_column(Text, primary_key=True, nullable=False)
    threshold_pct: Mapped[int] = mapped_column(SmallInteger, primary_key=True, nullable=False)
    amount_eur: Mapped[Decimal] = mapped_column(Numeric(12, 2), primary_key=True, nullable=False)
    spent_eur: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    raised_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    recipients: Mapped[str] = mapped_column(Text, nullable=False)
