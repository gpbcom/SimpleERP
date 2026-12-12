from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import Optional
from uuid import UUID

# Third-party imports
from sqlalchemy import CheckConstraint, DateTime, Index, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class CopyReadTable(TableBase):
    """One read of a masked copy, served or refused, kept after the copy.

    Attributes:
        id (UUID): The read, a time-ordered identifier given by the database.
        run_id (str): The run named by the read, which a refused read may take from anywhere.
        company_id (str): The company whose copy was read.
        tool (str): The tool that read.
        outcome (str): One of refused, served.
        read_at (datetime): When the copy was read.
        reason (Optional[str]): Why the read was refused.
    """

    __tablename__ = "copy_read"
    __table_args__ = (
        CheckConstraint(
            "char_length(run_id) BETWEEN 1 AND 512",
            name="copy_read_run_id_check",
        ),
        CheckConstraint(
            "char_length(company_id) BETWEEN 1 AND 128",
            name="copy_read_company_id_check",
        ),
        CheckConstraint(
            "char_length(tool) >= 1",
            name="copy_read_tool_check",
        ),
        CheckConstraint(
            "outcome IN ('refused', 'served')",
            name="copy_read_outcome_check",
        ),
        CheckConstraint(
            "char_length(reason) >= 1",
            name="copy_read_reason_check",
        ),
        Index("copy_read_run_id_idx", "run_id", "read_at", "id"),
        Index("copy_read_company_id_idx", "company_id", "read_at", "id"),
        {"schema": "devops"},
    )

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, server_default=text("uuidv7()"))
    run_id: Mapped[str] = mapped_column(Text, nullable=False)
    company_id: Mapped[str] = mapped_column(Text, nullable=False)
    tool: Mapped[str] = mapped_column(Text, nullable=False)
    outcome: Mapped[str] = mapped_column(Text, nullable=False)
    read_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
