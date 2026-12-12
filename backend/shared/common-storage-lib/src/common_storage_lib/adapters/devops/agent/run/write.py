from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.agent.run.write import AgentRunWriteTable
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import WriteKind
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite


class AgentRunWriteAdapter(TableAdapter[DevOpsAgentWrite, AgentRunWriteTable]):
    """The adapter of one agent write, with the keys its model lacks.

    Attributes:
        run_id (RecordId): The run the row belongs to.
        position (int): The place of the row among those of its run.
        logger (Logger): Logger instance.
    """

    def __init__(self, run_id: RecordId, position: int, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            run_id (RecordId): The run the row belongs to.
            position (int): The place of the row among those of its run.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.run_id = run_id
        self.position = position

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[AgentRunWriteTable]:
        """Give the table class of the agent write row.

        Returns:
            Type[AgentRunWriteTable]: The table class.
        """
        return AgentRunWriteTable

    def to_rows(self, model: DevOpsAgentWrite) -> List[TableBase]:
        """Give the row of one agent write.

        Args:
            model (DevOpsAgentWrite): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a agent write.")
        row = AgentRunWriteTable(
            run_id=self.run_id.value,
            position=self.position,
            kind=model.kind.value,
            reference=model.reference,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> DevOpsAgentWrite:
        """Build a agent write back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            DevOpsAgentWrite: The model.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it belongs to another table.
        """
        self.logger.info("Start building a agent write from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], AgentRunWriteTable):
            self.logger.error("Expected one agent write row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one agent write row.")
        row = rows[0]
        return DevOpsAgentWrite(
            kind=WriteKind(row.kind),
            reference=row.reference,
        )
