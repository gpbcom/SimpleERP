from __future__ import annotations

from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from common_storage_lib.tables.base.table import TableBase


class TitleRow(TableBase):
    """One translated title of a parent row.

    Attributes:
        parent_id (str): The key of the parent row.
        language (str): The language of the text.
        text (str): The text.
    """

    __tablename__ = "adapter_test_title"

    parent_id: Mapped[str] = mapped_column(Text, primary_key=True)
    language: Mapped[str] = mapped_column(Text, primary_key=True)
    text: Mapped[str] = mapped_column(Text, nullable=False)
