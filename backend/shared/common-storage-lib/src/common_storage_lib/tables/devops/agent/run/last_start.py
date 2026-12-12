from __future__ import annotations

# Standard library imports
from datetime import datetime

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, Index, Integer
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class AgentRunRequestTable(TableBase):
    """When each request last had a run.

    Attributes:
        request_number (int): The request.
        last_started_at (datetime): When its last run started.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "agent_run_request"
    __table_args__ = (
        CheckConstraint("request_number >= 1", name="agent_run_request_request_number_check"),
        Index("agent_run_request_last_idx", "last_started_at", "request_number"),
        {"schema": "devops"},
    )

    request_number: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    last_started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
