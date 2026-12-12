from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.copy.masked.event.value import MaskedCopyEventValueAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyEventAdapter(TableAdapter[MaskedCopy, MaskedCopyEventTable]):
    """The adapter of the masked events of a copy, with the value rows of their content.

    Attributes:
        values (MaskedCopyEventValueAdapter): The adapter of the content of the events.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter and the adapter of the content.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.values = MaskedCopyEventValueAdapter()

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[MaskedCopyEventTable]:
        """Give the table class of the event rows.

        Returns:
            Type[MaskedCopyEventTable]: The table class.
        """
        return MaskedCopyEventTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give each event row followed by the value rows of its content.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The rows, each event row before its value rows.
        """
        self.logger.info("Start giving the event rows of run %s.", model.run_id.value)
        rows: List[TableBase] = []
        for position, content in enumerate(model.events):
            event = MaskedCopyEventTable(run_id=model.run_id.value, position=position)
            rows.append(event)
            rows.extend(self.values.to_values(event, content))
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy with only its events filled, from the copy row, the event rows and their value rows.

        Args:
            rows (List[TableBase]): The rows, in any order. Other rows are left out.

        Returns:
            MaskedCopy: The copy.

        Raises:
            SEAdapterRowsError: If the copy row is missing, or the event rows and the value rows do not match.
        """
        self.logger.info("Start building the events of a copy from %d rows.", len(rows))
        model = self.values.to_model(rows)
        wanted = len([row for row in rows if isinstance(row, MaskedCopyEventTable)])
        if wanted != len(model.events):
            self.logger.error("The event rows and the value rows of run %s do not match.", model.run_id.value)
            raise SEAdapterRowsError("The event rows and the value rows do not match.")
        return model
