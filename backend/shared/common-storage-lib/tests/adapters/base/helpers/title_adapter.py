from __future__ import annotations

from typing import List, Tuple, Type

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.translation import TranslationAdapter
from common_storage_lib.tables.base.table import TableBase
from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.title_row import TitleRow


class TitleAdapter(TranslationAdapter[List[Tuple[str, str]], TitleRow]):
    """A concrete translation adapter whose model is the list of ``(language, text)`` pairs."""

    PARENT_ID = "p1"

    @property
    def table(self) -> Type[TitleRow]:
        """Give the table of the title rows.

        Returns:
            Type[TitleRow]: The table class.
        """
        return TitleRow

    def to_rows(self, model: List[Tuple[str, str]]) -> List[TableBase]:
        """Give the parent row, then the title rows.

        Args:
            model (List[Tuple[str, str]]): The pairs.

        Returns:
            List[TableBase]: The rows, the parent first.
        """
        parent = ParentRow(id=self.PARENT_ID)
        rows: List[TableBase] = [parent]
        rows.extend(self.to_translations(parent, model))
        return rows

    def to_model(self, rows: List[TableBase]) -> List[Tuple[str, str]]:
        """Build the pairs back from the parent row and the title rows.

        Args:
            rows (List[TableBase]): The rows.

        Returns:
            List[Tuple[str, str]]: The pairs, sorted by language.

        Raises:
            SEAdapterRowsError: If the parent row is missing or a row belongs to another table.
        """
        titles = [row for row in rows if isinstance(row, TitleRow)]
        parents = [row for row in rows if isinstance(row, ParentRow)]
        if len(parents) != 1 or len(parents) + len(titles) != len(rows):
            raise SEAdapterRowsError("The rows are not those of one parent and its titles.")
        return self.to_texts(titles)

    def _row(self, parent: TableBase, language: str, text: str) -> TitleRow:
        """Give a new title row with the parent's key.

        Args:
            parent (TableBase): The parent row.
            language (str): The language.
            text (str): The text.

        Returns:
            TitleRow: The new row.
        """
        assert isinstance(parent, ParentRow)
        return TitleRow(parent_id=parent.id, language=language, text=text)

    def _pair(self, row: TitleRow) -> Tuple[str, str]:
        """Give the language and the text of a row.

        Args:
            row (TitleRow): The row.

        Returns:
            Tuple[str, str]: The language and the text.
        """
        return (row.language, row.text)
