from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal
from typing import ClassVar, Optional

# Third-party imports
from sqlalchemy import Boolean, DateTime, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column

# First-party imports
from common_storage_lib.tables.base.enums import ValueKind


class ValueColumns:
    """The columns of one typed value row of a free-form document, after the keys of its parent.

    Attributes:
        KIND_CHECK (ClassVar[str]): The SQL of the ``<table>_kind_check`` constraint: the kind is a ``ValueKind``.
        VALUE_CHECK (ClassVar[str]): The SQL of the ``<table>_value_check`` constraint: the column of the kind is set.
        path (str): The JSON Pointer of the value from the document root.
        kind (str): The ``ValueKind`` of the value.
        text_value (Optional[str]): The value of a ``text`` row.
        number_value (Optional[Decimal]): The value of a ``number`` row.
        boolean_value (Optional[bool]): The value of a ``boolean`` row.
        date_value (Optional[datetime]): The value of a ``date`` row.

    Notes:
        - A table adds the keys of its parent before ``path`` in its primary key.
        - A table adds the two constraints itself, as ``CheckConstraint(ValueColumns.KIND_CHECK, name=...)``.
    """

    KIND_CHECK: ClassVar[str] = "kind IN (" + ", ".join(f"'{kind.value}'" for kind in ValueKind) + ")"
    VALUE_CHECK: ClassVar[str] = (
        f"(kind = '{ValueKind.TEXT.value}' AND text_value IS NOT NULL AND number_value IS NULL"
        " AND boolean_value IS NULL AND date_value IS NULL)"
        f" OR (kind = '{ValueKind.NUMBER.value}' AND number_value IS NOT NULL AND text_value IS NULL"
        " AND boolean_value IS NULL AND date_value IS NULL)"
        f" OR (kind = '{ValueKind.BOOLEAN.value}' AND boolean_value IS NOT NULL AND text_value IS NULL"
        " AND number_value IS NULL AND date_value IS NULL)"
        f" OR (kind = '{ValueKind.DATE.value}' AND date_value IS NOT NULL AND text_value IS NULL"
        " AND number_value IS NULL AND boolean_value IS NULL)"
        f" OR (kind IN ('{ValueKind.NULL.value}', '{ValueKind.EMPTY_LIST.value}', '{ValueKind.EMPTY_OBJECT.value}')"
        " AND text_value IS NULL AND number_value IS NULL AND boolean_value IS NULL AND date_value IS NULL)"
    )

    path: Mapped[str] = mapped_column(Text, primary_key=True)
    kind: Mapped[str] = mapped_column(Text, nullable=False)
    text_value: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    number_value: Mapped[Optional[Decimal]] = mapped_column(Numeric, nullable=True)
    boolean_value: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    date_value: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
