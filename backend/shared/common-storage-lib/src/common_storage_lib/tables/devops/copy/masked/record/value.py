from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKeyConstraint, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase


class MaskedCopyRecordValueTable(TableBase, ValueColumns):
    """One typed value of the content of a masked business record.

    Attributes:
        run_id (str): The run of the copy.
        record_type (str): The type of the record.
        position (int): The place of the record among those of its type.
        path (str): The JSON Pointer of the value from the root of the record.
        kind (str): The ``ValueKind`` of the value.
        text_value (Optional[str]): The value of a ``text`` row.
        number_value (Optional[Decimal]): The value of a ``number`` row.
        boolean_value (Optional[bool]): The value of a ``boolean`` row.
        date_value (Optional[datetime]): The value of a ``date`` row.

    Notes:
        - The rows are deleted with their record.
    """

    __tablename__ = "masked_copy_record_value"
    __table_args__ = (
        ForeignKeyConstraint(
            ["run_id", "record_type", "position"],
            [
                "devops.masked_copy_record.run_id",
                "devops.masked_copy_record.record_type",
                "devops.masked_copy_record.position",
            ],
            ondelete="CASCADE",
        ),
        CheckConstraint(ValueColumns.KIND_CHECK, name="masked_copy_record_value_kind_check"),
        CheckConstraint(ValueColumns.VALUE_CHECK, name="masked_copy_record_value_value_check"),
        {"schema": "devops"},
    )

    run_id: Mapped[str] = mapped_column(Text, primary_key=True)
    record_type: Mapped[str] = mapped_column(Text, primary_key=True)
    position: Mapped[int] = mapped_column(Integer, primary_key=True)
