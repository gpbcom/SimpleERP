from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class MaskedCopyLogTable(TableBase):
    """One masked log line.

    Attributes:
        run_id (str): The run of the copy, deleted with it.
        position (int): The place of the line.
        line (str): The masked line.
    """

    __tablename__ = "masked_copy_log"
    __table_args__ = (
        CheckConstraint(
            "position >= 0",
            name="masked_copy_log_position_check",
        ),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(
        Text, ForeignKey("devops.masked_copy.run_id", ondelete="CASCADE"), primary_key=True
    )
    position: Mapped[int] = mapped_column(Integer, primary_key=True)
    line: Mapped[str] = mapped_column(Text, nullable=False)
