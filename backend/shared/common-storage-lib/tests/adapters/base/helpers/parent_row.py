from __future__ import annotations

from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from common_storage_lib.tables.base.table import TableBase


class ParentRow(TableBase):
    """The own row of a throw-away table, the parent of the value and the translation rows.

    Attributes:
        id (str): The key.
    """

    __tablename__ = "adapter_test_parent"

    id: Mapped[str] = mapped_column(Text, primary_key=True)
