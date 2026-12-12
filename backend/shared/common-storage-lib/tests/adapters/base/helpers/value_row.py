from __future__ import annotations

from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase


class ValueRow(ValueColumns, TableBase):
    """One typed value of the document of a parent row.

    Attributes:
        parent_id (str): The key of the parent row, first part of the primary key.
    """

    __tablename__ = "adapter_test_value"

    parent_id: Mapped[str] = mapped_column(Text, primary_key=True)
