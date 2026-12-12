from __future__ import annotations

# Standard library imports
# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKeyConstraint, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class AgentRunWriteTable(TableBase):
    """One thing a run wrote, by its reference, never its content.

    Attributes:
        run_id (str): The run.
        position (int): The place in the run.
        kind (str): What was written.
        reference (str): The reference of what was written.
        __tablename__ (str): The name of the table, without its schema.
        __table_args__ (tuple): The constraints, the indexes and the schema of the table.
    """

    __tablename__ = "agent_run_write"
    __table_args__ = (
        CheckConstraint("position >= 0", name="agent_run_write_position_check"),
        CheckConstraint("kind IN ('branch', 'comment', 'issue', 'pull-request')", name="agent_run_write_kind_check"),
        CheckConstraint(
            "char_length(reference) BETWEEN 1 AND 512 AND reference !~ '[[:space:]]'",
            name="agent_run_write_reference_check",
        ),
        ForeignKeyConstraint(["run_id"], ["devops.agent_run.run_id"]),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(Text, primary_key=True, nullable=False)
    position: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False)
    kind: Mapped[str] = mapped_column(Text, nullable=False)
    reference: Mapped[str] = mapped_column(Text, nullable=False)
