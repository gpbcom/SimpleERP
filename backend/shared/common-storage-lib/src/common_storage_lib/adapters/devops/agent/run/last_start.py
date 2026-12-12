from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.agent.run.last_start import AgentRunRequestTable
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun


class AgentRunRequestAdapter(TableAdapter[DevOpsAgentRun, AgentRunRequestTable]):
    """The adapter of the last start of a request."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[AgentRunRequestTable]:
        """Give the table class of the last start of a request row.

        Returns:
            Type[AgentRunRequestTable]: The table class.
        """
        return AgentRunRequestTable

    def to_rows(self, model: DevOpsAgentRun) -> List[TableBase]:
        """Give the row of one last start of a request.

        Args:
            model (DevOpsAgentRun): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a last start of a request.")
        row = AgentRunRequestTable(
            request_number=model.request,
            last_started_at=model.started_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> DevOpsAgentRun:
        """Build a last start of a request back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            DevOpsAgentRun: Never returned, the call always raises.

        Raises:
            SEAdapterRowsError: Always: if there is not exactly one row of this table, or because a request and its
                last start do not make a run.
        """
        self.logger.info("Start building a last start of a request from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], AgentRunRequestTable):
            self.logger.error("Expected one last start of a request row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one last start of a request row.")
        self.logger.error("The row of the last start of a request does not make a DevOpsAgentRun.")
        raise SEAdapterRowsError("The row of the last start of a request does not make a DevOpsAgentRun.")
