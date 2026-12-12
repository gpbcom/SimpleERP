from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKeyConstraint, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase


class MaskedCopyEventValueTable(TableBase, ValueColumns):
    """One typed value of a masked event.

    Attributes:
        run_id (str): The run of the copy.
        position (int): The place of the event.
        path (str): The JSON Pointer of the value from the root of the event.
        kind (str): The ``ValueKind`` of the value.
        text_value (Optional[str]): The value of a ``text`` row.
        number_value (Optional[Decimal]): The value of a ``number`` row.
        boolean_value (Optional[bool]): The value of a ``boolean`` row.
        date_value (Optional[datetime]): The value of a ``date`` row.

    Notes:
        - The rows are deleted with their event.
    """

    __tablename__ = "masked_copy_event_value"
    __table_args__ = (
        ForeignKeyConstraint(
            ["run_id", "position"],
            ["devops.masked_copy_event.run_id", "devops.masked_copy_event.position"],
            ondelete="CASCADE",
        ),
        CheckConstraint(ValueColumns.KIND_CHECK, name="masked_copy_event_value_kind_check"),
        CheckConstraint(ValueColumns.VALUE_CHECK, name="masked_copy_event_value_value_check"),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(Text, primary_key=True)
    position: Mapped[int] = mapped_column(Integer, primary_key=True)
