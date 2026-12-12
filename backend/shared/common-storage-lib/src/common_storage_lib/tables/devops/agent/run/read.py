from __future__ import annotations

# Standard library imports
from typing import Optional

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKeyConstraint, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class AgentRunReadTable(TableBase):
    """One thing a run read, by its reference, never its content.

    Attributes:
        run_id (str): The run.
        position (int): The place in the run.
        target (str): What was read.
        reference (str): The reference of what was read.
        customer_ref (Optional[str]): The customer reference.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "agent_run_read"
    __table_args__ = (
        CheckConstraint("position >= 0", name="agent_run_read_position_check"),
        CheckConstraint("target IN ('masked-copy', 'repository', 'specs')", name="agent_run_read_target_check"),
        CheckConstraint(
            "char_length(reference) BETWEEN 1 AND 512 AND reference !~ '[[:space:]]'",
            name="agent_run_read_reference_check",
        ),
        CheckConstraint(
            "char_length(customer_ref) BETWEEN 1 AND 128 AND customer_ref !~ '[[:space:]]'",
            name="agent_run_read_customer_ref_check",
        ),
        ForeignKeyConstraint(["run_id"], ["devops.agent_run.run_id"]),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(Text, primary_key=True, nullable=False)
    position: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    target: Mapped[str] = mapped_column(Text, nullable=False)
    reference: Mapped[str] = mapped_column(Text, nullable=False)
    customer_ref: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
