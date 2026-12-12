from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.agent.run.read import AgentRunReadTable
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead


class AgentRunReadAdapter(TableAdapter[DevOpsAgentRead, AgentRunReadTable]):
    """The adapter of one agent read, with the keys its model lacks.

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
    def table(self) -> Type[AgentRunReadTable]:
        """Give the table class of the agent read row.

        Returns:
            Type[AgentRunReadTable]: The table class.
        """
        return AgentRunReadTable

    def to_rows(self, model: DevOpsAgentRead) -> List[TableBase]:
        """Give the row of one agent read.

        Args:
            model (DevOpsAgentRead): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a agent read.")
        row = AgentRunReadTable(
            run_id=self.run_id.value,
            position=self.position,
            target=model.target.value,
            reference=model.reference,
            customer_ref=model.customer_ref.value if model.customer_ref is not None else None,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> DevOpsAgentRead:
        """Build a agent read back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            DevOpsAgentRead: The model.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it belongs to another table.
        """
        self.logger.info("Start building a agent read from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], AgentRunReadTable):
            self.logger.error("Expected one agent read row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one agent read row.")
        row = rows[0]
        return DevOpsAgentRead(
            target=ReadTarget(row.target),
            reference=row.reference,
            customer_ref=RecordId(value=row.customer_ref) if row.customer_ref is not None else None,
        )
