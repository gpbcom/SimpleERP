from __future__ import annotations

# Third-party imports
from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.columns.value import ValueColumns
from common_storage_lib.tables.base.table import TableBase


class CompanySourceValueTable(TableBase, ValueColumns):
    """One typed value of the document of a hosted company.

    Attributes:
        company_id (str): The company, whose rows are deleted with it.
        path (str): The JSON Pointer of the value from the root of the document.
        kind (str): The ``ValueKind`` of the value.
        text_value (Optional[str]): The value of a ``text`` row.
        number_value (Optional[Decimal]): The value of a ``number`` row.
        boolean_value (Optional[bool]): The value of a ``boolean`` row.
        date_value (Optional[datetime]): The value of a ``date`` row.
    """

    __tablename__ = "company_source_value"
    __table_args__ = (
        CheckConstraint(ValueColumns.KIND_CHECK, name="company_source_value_kind_check"),
        CheckConstraint(ValueColumns.VALUE_CHECK, name="company_source_value_value_check"),
        {"schema": "source"},
    )

    company_id: Mapped[str] = mapped_column(
        Text, ForeignKey("source.company_source.company_id", ondelete="CASCADE"), primary_key=True
    )
