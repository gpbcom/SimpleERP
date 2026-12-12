from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.agent.right import AgentRightTable
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class AgentRightAdapter(TableAdapter[DevOpsAgentRight, AgentRightTable]):
    """The adapter of the agent right."""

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
    def table(self) -> Type[AgentRightTable]:
        """Give the table class of the agent right row.

        Returns:
            Type[AgentRightTable]: The table class.
        """
        return AgentRightTable

    def to_rows(self, model: DevOpsAgentRight) -> List[TableBase]:
        """Give the row of one agent right.

        Args:
            model (DevOpsAgentRight): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a agent right.")
        row = AgentRightTable(
            repository=model.repository,
            permission=model.permission.value,
            granted=model.granted,
            changed_by=model.changed_by.value,
            changed_at=model.changed_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> DevOpsAgentRight:
        """Build a agent right back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            DevOpsAgentRight: The model.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it belongs to another table.
        """
        self.logger.info("Start building a agent right from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], AgentRightTable):
            self.logger.error("Expected one agent right row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one agent right row.")
        row = rows[0]
        return DevOpsAgentRight(
            repository=row.repository,
            permission=AgentPermission(row.permission),
            granted=row.granted,
            changed_by=ActorRole(row.changed_by),
            changed_at=row.changed_at,
        )
