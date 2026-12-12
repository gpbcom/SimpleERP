from __future__ import annotations

from typing import List, Type

from pydantic import JsonValue

from common_storage_lib.adapters.base.document import DocumentAdapter
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.tables.base.table import TableBase
from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.value_row import ValueRow


class ValueAdapter(DocumentAdapter[JsonValue, ValueRow]):
    """A concrete document adapter whose model is the document itself, kept in ``ParentRow`` and ``ValueRow``."""

    PARENT_ID = "p1"

    @property
    def table(self) -> Type[ValueRow]:
        """Give the table of the value rows.

        Returns:
            Type[ValueRow]: The table class.
        """
        return ValueRow

    def to_rows(self, model: JsonValue) -> List[TableBase]:
        """Give the parent row, then the value rows.

        Args:
            model (JsonValue): The document.

        Returns:
            List[TableBase]: The rows, the parent first.
        """
        parent = ParentRow(id=self.PARENT_ID)
        rows: List[TableBase] = [parent]
        rows.extend(self.to_values(parent, model))
        return rows

    def to_model(self, rows: List[TableBase]) -> JsonValue:
        """Build the document back from the parent row and the value rows.

        Args:
            rows (List[TableBase]): The rows.

        Returns:
            JsonValue: The document.

        Raises:
            SEAdapterRowsError: If the parent row is missing or a row belongs to another table.
        """
        values = [row for row in rows if isinstance(row, ValueRow)]
        parents = [row for row in rows if isinstance(row, ParentRow)]
        if len(parents) != 1 or len(parents) + len(values) != len(rows):
            raise SEAdapterRowsError("The rows are not those of one parent and its values.")
        return self.to_document(values)

    def _row(self, parent: TableBase, path: str) -> ValueRow:
        """Give a new value row with the parent's key and this path.

        Args:
            parent (TableBase): The parent row.
            path (str): The path of the value.

        Returns:
            ValueRow: The new row.
        """
        assert isinstance(parent, ParentRow)
        return ValueRow(parent_id=parent.id, path=path)
