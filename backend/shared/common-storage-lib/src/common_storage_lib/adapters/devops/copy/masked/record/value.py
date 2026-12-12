from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import Dict, List, Optional, Tuple, Type

# Third-party imports
from pydantic import JsonValue

# First-party imports
from common_storage_lib.adapters.base.document import DocumentAdapter
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.header import MaskedCopyHeader
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable
from common_storage_lib.tables.devops.copy.masked.record.value import MaskedCopyRecordValueTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyRecordValueAdapter(DocumentAdapter[MaskedCopy, MaskedCopyRecordValueTable]):
    """The adapter of the content of the masked records, one value row per leaf.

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

    def _row(self, parent: TableBase, path: str) -> MaskedCopyRecordValueTable:
        """Give a new value row with the keys of the record row and this path.

        Args:
            parent (TableBase): The record row.
            path (str): The path of the value.

        Returns:
            MaskedCopyRecordValueTable: The new row.

        Raises:
            SEAdapterRowsError: If the parent is not a record row.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        if not isinstance(parent, MaskedCopyRecordTable):
            self.logger.error("The parent of a value row is a %s, not a record row.", type(parent).__name__)
            raise SEAdapterRowsError("The parent of a value row is not a record row.")
        return MaskedCopyRecordValueTable(
            run_id=parent.run_id, record_type=parent.record_type, position=parent.position, path=path
        )

    def _contents(self, values: List[MaskedCopyRecordValueTable]) -> Dict[str, List[Dict[str, JsonValue]]]:
        """Build the records of each type from the value rows.

        Args:
            values (List[MaskedCopyRecordValueTable]): The value rows.

        Returns:
            Dict[str, List[Dict[str, JsonValue]]]: The records by type, in the order of their positions.

        Raises:
            SEAdapterRowsError: If a content is not an object.

        Notes:
            - The positions need not be consecutive: a page of one type keeps the positions of the whole run.
        """
        groups: Dict[Tuple[str, int], List[MaskedCopyRecordValueTable]] = {}
        for value in values:
            groups.setdefault((value.record_type, value.position), []).append(value)
        found: Dict[str, Dict[int, Dict[str, JsonValue]]] = {}
        for (record_type, position), group in groups.items():
            document = self.to_document(group)
            if not isinstance(document, dict):
                self.logger.error("A record of type %s is not an object.", record_type)
                raise SEAdapterRowsError("A record is not an object.")
            found.setdefault(record_type, {})[position] = document
        records: Dict[str, List[Dict[str, JsonValue]]] = {}
        for record_type, positions in found.items():
            records[record_type] = [positions[position] for position in sorted(positions)]
        return records

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[MaskedCopyRecordValueTable]:
        """Give the table class of the value rows.

        Returns:
            Type[MaskedCopyRecordValueTable]: The table class.
        """
        return MaskedCopyRecordValueTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give the value rows of every record of a copy, and no other row.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The value rows, record by record.
        """
        self.logger.info("Start giving the record value rows of run %s.", model.run_id.value)
        rows: List[TableBase] = []
        for record_type, contents in model.records.items():
            for position, content in enumerate(contents):
                parent = MaskedCopyRecordTable(run_id=model.run_id.value, record_type=record_type, position=position)
                rows.extend(self.to_values(parent, content))
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy with only its records filled, from the copy row and the value rows.

        Args:
            rows (List[TableBase]): The copy row and the value rows, in any order. Other rows are left out.

        Returns:
            MaskedCopy: The copy, whose record types without a record hold an empty list.

        Raises:
            SEAdapterRowsError: If the copy row is missing, or the value rows do not make records.
        """
        self.logger.info("Start building the records of a copy from %d rows.", len(rows))
        copy = self.header.row(rows)
        contents = self._contents([row for row in rows if isinstance(row, MaskedCopyRecordValueTable)])
        records: Dict[str, List[Dict[str, JsonValue]]] = {record_type: [] for record_type in copy.record_types}
        records.update(contents)
        return self.header.model(copy).model_copy(update={"records": records})
