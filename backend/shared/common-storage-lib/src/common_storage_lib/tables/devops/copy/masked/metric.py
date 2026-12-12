from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, Double, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.table import TableBase


class MaskedCopyMetricTable(TableBase):
    """One measure of the company.

    Attributes:
        run_id (str): The run of the copy, deleted with it.
        name (str): The name of the measure.
        value (float): The measure.
    """

    __tablename__ = "masked_copy_metric"
    __table_args__ = (
        CheckConstraint(
            "char_length(name) >= 1",
            name="masked_copy_metric_name_check",
        ),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(
        Text, ForeignKey("devops.masked_copy.run_id", ondelete="CASCADE"), primary_key=True
    )
    name: Mapped[str] = mapped_column(Text, primary_key=True)
    value: Mapped[float] = mapped_column(Double, nullable=False)
