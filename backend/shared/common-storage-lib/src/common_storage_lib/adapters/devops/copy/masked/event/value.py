from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Dict, List, Optional, Type

# Third-party imports
from pydantic import JsonValue

# First-party imports
from common_storage_lib.adapters.base.document import DocumentAdapter
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.header import MaskedCopyHeader
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable
from common_storage_lib.tables.devops.copy.masked.event.value import MaskedCopyEventValueTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyEventValueAdapter(DocumentAdapter[MaskedCopy, MaskedCopyEventValueTable]):
    """The adapter of the content of the masked events, one value row per leaf.

    Attributes:
        header (MaskedCopyHeader): The helper that finds the copy row and builds the model.

    Notes:
        - **A content is never logged.**
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.header = MaskedCopyHeader()

    ############################
    # Internal Helpers Methods #
    ############################

    def _row(self, parent: TableBase, path: str) -> MaskedCopyEventValueTable:
        """Give a new value row with the keys of the event row and this path.

        Args:
            parent (TableBase): The event row.
            path (str): The path of the value.

        Returns:
            MaskedCopyEventValueTable: The new row.

        Raises:
            SEAdapterRowsError: If the parent is not an event row.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        if not isinstance(parent, MaskedCopyEventTable):
            self.logger.error("The parent of a value row is a %s, not an event row.", type(parent).__name__)
            raise SEAdapterRowsError("The parent of a value row is not an event row.")
        return MaskedCopyEventValueTable(run_id=parent.run_id, position=parent.position, path=path)

    def _contents(self, values: List[MaskedCopyEventValueTable]) -> List[Dict[str, JsonValue]]:
        """Build the events from the value rows.

        Args:
            values (List[MaskedCopyEventValueTable]): The value rows.

        Returns:
            List[Dict[str, JsonValue]]: The events, in the order of their positions.

        Raises:
            SEAdapterRowsError: If a content is not an object.

        Notes:
            - The positions need not be consecutive.
        """
        groups: Dict[int, List[MaskedCopyEventValueTable]] = {}
        for value in values:
            groups.setdefault(value.position, []).append(value)
        events: List[Dict[str, JsonValue]] = []
        for position in sorted(groups):
            document = self.to_document(groups[position])
            if not isinstance(document, dict):
                self.logger.error("The event at position %d is not an object.", position)
                raise SEAdapterRowsError("An event is not an object.")
            events.append(document)
        return events

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[MaskedCopyEventValueTable]:
        """Give the table class of the value rows.

        Returns:
            Type[MaskedCopyEventValueTable]: The table class.
        """
        return MaskedCopyEventValueTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give the value rows of every event of a copy, and no other row.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The value rows, event by event.
        """
        self.logger.info("Start giving the event value rows of run %s.", model.run_id.value)
        rows: List[TableBase] = []
        for position, content in enumerate(model.events):
            parent = MaskedCopyEventTable(run_id=model.run_id.value, position=position)
            rows.extend(self.to_values(parent, content))
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy with only its events filled, from the copy row and the value rows.

        Args:
            rows (List[TableBase]): The copy row and the value rows, in any order. Other rows are left out.

        Returns:
            MaskedCopy: The copy.

        Raises:
            SEAdapterRowsError: If the copy row is missing, or the value rows do not make events.
        """
        self.logger.info("Start building the events of a copy from %d rows.", len(rows))
        copy = self.header.row(rows)
        events = self._contents([row for row in rows if isinstance(row, MaskedCopyEventValueTable)])
        return self.header.model(copy).model_copy(update={"events": events})
