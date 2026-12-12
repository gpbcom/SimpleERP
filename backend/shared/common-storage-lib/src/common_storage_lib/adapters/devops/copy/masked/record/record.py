from __future__ import annotations

# Standard library imports
from collections import Counter
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.copy.masked.record.value import MaskedCopyRecordValueAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyRecordAdapter(TableAdapter[MaskedCopy, MaskedCopyRecordTable]):
    """The adapter of the masked records of a copy, with the value rows of their content.

    Attributes:
        values (MaskedCopyRecordValueAdapter): The adapter of the content of the records.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter and the adapter of the content.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.values = MaskedCopyRecordValueAdapter()

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[MaskedCopyRecordTable]:
        """Give the table class of the record rows.

        Returns:
            Type[MaskedCopyRecordTable]: The table class.
        """
        return MaskedCopyRecordTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give each record row followed by the value rows of its content.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The rows, each record row before its value rows.
        """
        self.logger.info("Start giving the record rows of run %s.", model.run_id.value)
        rows: List[TableBase] = []
        for record_type, contents in model.records.items():
            for position, content in enumerate(contents):
                record = MaskedCopyRecordTable(run_id=model.run_id.value, record_type=record_type, position=position)
                rows.append(record)
                rows.extend(self.values.to_values(record, content))
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy with only its records filled, from the copy row, the record rows and their value rows.

        Args:
            rows (List[TableBase]): The rows, in any order. Other rows are left out.

        Returns:
            MaskedCopy: The copy.

        Raises:
            SEAdapterRowsError: If the copy row is missing, or the record rows and the value rows do not match.
        """
        self.logger.info("Start building the records of a copy from %d rows.", len(rows))
        model = self.values.to_model(rows)
        wanted = Counter(row.record_type for row in rows if isinstance(row, MaskedCopyRecordTable))
        found = Counter({record_type: len(contents) for record_type, contents in model.records.items() if contents})
        if wanted != found:
            self.logger.error("The record rows and the value rows of run %s do not match.", model.run_id.value)
            raise SEAdapterRowsError("The record rows and the value rows do not match.")
        return model
