from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.outbox.event import OutboxEventTable


class OutboxEventValueTable(ValueColumns, TableBase):
    """The table ``outbox_event_value``, one typed row per value of the payload of an event.

    Attributes:
        event_id (str): The event the value belongs to.

    Notes:
        - The rows of an event are deleted with it (``ON DELETE CASCADE``).
    """

    __tablename__ = "outbox_event_value"
    __table_args__ = (
        CheckConstraint(ValueColumns.KIND_CHECK, name="outbox_event_value_kind_check"),
        CheckConstraint(ValueColumns.VALUE_CHECK, name="outbox_event_value_value_check"),
        {"schema": OutboxEventTable.SCHEMA},
    )

    event_id: Mapped[str] = mapped_column(
        Text,
        ForeignKey(f"{OutboxEventTable.SCHEMA}.outbox_event.event_id", ondelete="CASCADE"),
        primary_key=True,
        sort_order=-1,
    )
