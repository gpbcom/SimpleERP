from __future__ import annotations

# Standard library imports
from abc import abstractmethod
from logging import Logger
from typing import List, Optional, Tuple

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase


class TranslationAdapter[ModelT, RowT: TableBase](TableAdapter[ModelT, RowT]):
    """The adapter of a text in several languages, kept in a translation table.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter of a translated text.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

    ############################
    # Internal Helpers Methods #
    ############################

    @abstractmethod
    def _row(self, parent: TableBase, language: str, text: str) -> RowT:
        """Give a new translation row with the parent's keys.

        Args:
            parent (TableBase): The parent row.
            language (str): The language.
            text (str): The text.

        Returns:
            RowT: The new row.
        """

    @abstractmethod
    def _pair(self, row: RowT) -> Tuple[str, str]:
        """Give the language and the text of a translation row.

        Args:
            row (RowT): The row.

        Returns:
            Tuple[str, str]: The language and the text.
        """

    ############################
    # Publicly Exposed Methods #
    ############################

    def to_translations(self, parent: TableBase, texts: List[Tuple[str, str]]) -> List[RowT]:
        """Give one translation row per ``(language, text)`` pair, sorted by language.

        Args:
            parent (TableBase): The parent row.
            texts (List[Tuple[str, str]]): The ``(language, text)`` pairs.

        Returns:
            List[RowT]: The rows, sorted by language.
        """
        self.logger.info("Start storing %d translations ...", len(texts))
        rows = [self._row(parent, language, text) for language, text in sorted(texts)]
        self.logger.info("Stored %d translations.", len(rows))
        return rows

    def to_texts(self, rows: List[RowT]) -> List[Tuple[str, str]]:
        """Give the ``(language, text)`` pairs of translation rows, sorted by language.

        Args:
            rows (List[RowT]): The rows.

        Returns:
            List[Tuple[str, str]]: The pairs, sorted by language.
        """
        self.logger.info("Start reading %d translations ...", len(rows))
        texts = sorted(self._pair(row) for row in rows)
        self.logger.info("Read %d translations.", len(texts))
        return texts
