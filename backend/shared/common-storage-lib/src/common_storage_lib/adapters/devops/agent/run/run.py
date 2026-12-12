from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.agent.run.read import AgentRunReadAdapter
from common_storage_lib.adapters.devops.agent.run.write import AgentRunWriteAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.agent.run.read import AgentRunReadTable
from common_storage_lib.tables.devops.agent.run.run import AgentRunTable
from common_storage_lib.tables.devops.agent.run.write import AgentRunWriteTable
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun


class AgentRunAdapter(TableAdapter[DevOpsAgentRun, AgentRunTable]):
    """The adapter of the agent runs, with the rows of their reads and their writes."""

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
    def table(self) -> Type[AgentRunTable]:
        """Give the table class of the run row.

        Returns:
            Type[AgentRunTable]: The table class.
        """
        return AgentRunTable

    def to_rows(self, model: DevOpsAgentRun) -> List[TableBase]:
        """Give the run row, then the rows of its reads, then those of its writes.

        Args:
            model (DevOpsAgentRun): The run.

        Returns:
            List[TableBase]: The rows, the run first, the reads and the writes in their order.
        """
        self.logger.info("Start giving the rows of agent run %s.", model.run_id.value)
        run = AgentRunTable(
            run_id=model.run_id.value,
            repository=model.repository,
            request_number=model.request,
            workflow=model.workflow,
            customer_ref=model.customer_ref.value if model.customer_ref is not None else None,
            started_at=model.started_at,
            ended_at=model.ended_at,
            turns=model.turns,
            input_tokens=model.input_tokens,
            output_tokens=model.output_tokens,
            cost_usd=model.cost_usd,
            requested_at=model.requested_at,
            user_ticket_at=model.user_ticket_at,
            released_at=model.released_at,
            approved_first_time=model.approved_first_time,
            first_candidate_passed=model.first_candidate_passed,
            revision=model.revision,
            candidates_rejected=model.candidates_rejected,
            spec_checks_run=model.spec_checks_run,
            spec_checks_passed=model.spec_checks_passed,
            work_kind=model.work_kind.value if model.work_kind is not None else None,
        )
        rows: List[TableBase] = [run]
        for position, read in enumerate(model.reads):
            rows.extend(AgentRunReadAdapter(run_id=model.run_id, position=position).to_rows(read))
        for position, write in enumerate(model.writes):
            rows.extend(AgentRunWriteAdapter(run_id=model.run_id, position=position).to_rows(write))
        return rows

    def to_model(self, rows: List[TableBase]) -> DevOpsAgentRun:
        """Build a run back from its row, its read rows and its write rows.

        Args:
            rows (List[TableBase]): The rows of the run and of its reads and writes.

        Returns:
            DevOpsAgentRun: The run, its reads and writes in the order of their positions.

        Raises:
            SEAdapterRowsError: If there is not exactly one run row, or a row belongs to another table.
        """
        self.logger.info("Start building an agent run from %d rows.", len(rows))
        runs = [row for row in rows if isinstance(row, AgentRunTable)]
        reads = sorted((row for row in rows if isinstance(row, AgentRunReadTable)), key=lambda row: row.position)
        writes = sorted((row for row in rows if isinstance(row, AgentRunWriteTable)), key=lambda row: row.position)
        if len(runs) != 1 or len(runs) + len(reads) + len(writes) != len(rows):
            self.logger.error("Expected one agent run row and its child rows, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one agent run row and its read and write rows.")
        run = runs[0]
        return DevOpsAgentRun(
            run_id=RecordId(value=run.run_id),
            repository=run.repository,
            request=run.request_number,
            workflow=run.workflow,
            customer_ref=RecordId(value=run.customer_ref) if run.customer_ref is not None else None,
            started_at=run.started_at,
            ended_at=run.ended_at,
            turns=run.turns,
            input_tokens=run.input_tokens,
            output_tokens=run.output_tokens,
            cost_usd=run.cost_usd,
            reads=[
                AgentRunReadAdapter(run_id=RecordId(value=read.run_id), position=read.position).to_model([read])
                for read in reads
            ],
            writes=[
                AgentRunWriteAdapter(run_id=RecordId(value=write.run_id), position=write.position).to_model([write])
                for write in writes
            ],
            requested_at=run.requested_at,
            user_ticket_at=run.user_ticket_at,
            released_at=run.released_at,
            approved_first_time=run.approved_first_time,
            first_candidate_passed=run.first_candidate_passed,
            revision=run.revision,
            candidates_rejected=run.candidates_rejected,
            spec_checks_run=run.spec_checks_run,
            spec_checks_passed=run.spec_checks_passed,
            work_kind=WorkKind(run.work_kind) if run.work_kind is not None else None,
        )
