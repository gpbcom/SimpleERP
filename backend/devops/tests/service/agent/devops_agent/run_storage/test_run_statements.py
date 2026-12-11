from __future__ import annotations

from typing import List

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission
from tests.service.agent.devops_agent.helpers import OTHER_CUSTOMER, RUN_CUSTOMER, a_pull_request, a_right, a_run
from tests.support.audit.statement_count import StatementCount


class TestDevOpsAgentServiceRunStatements:
    """The tests that the statements of a run do not grow with its number of reads."""

    def reads(self, count: int) -> List[DevOpsAgentRead]:
        """Build reads that alternate between the repository and masked copies of two customers.

        Args:
            count (int): The number of reads to build.

        Returns:
            The reads.
        """
        reads: List[DevOpsAgentRead] = []
        for index in range(count):
            if index % 2:
                customer = OTHER_CUSTOMER if index % 4 == 1 else RUN_CUSTOMER
                reads.append(
                    DevOpsAgentRead(
                        target=ReadTarget.MASKED_COPY, reference=f"reference-{index}", customer_ref=customer
                    )
                )
            else:
                reads.append(DevOpsAgentRead(target=ReadTarget.REPOSITORY, reference=f"reference-{index}"))
        return reads

    async def test_a_run_is_audited_with_as_many_statements_for_one_read_as_for_a_hundred(
        self,
        run_service: DevOpsAgentService,
        devops_agent_repository: DevOpsAgentRepository,
        statements: StatementCount,
    ) -> None:
        """Check that recording and auditing a run of 100 reads runs as many statements as a run of one read.

        Args:
            run_service (DevOpsAgentService): The service that records runs.
            devops_agent_repository (DevOpsAgentRepository): The repository of the agent.
            statements (StatementCount): The counter of the statements run.
        """
        await devops_agent_repository.create_right(a_right(AgentPermission.MASKED_COPY_READ))
        await devops_agent_repository.create_right(a_right(AgentPermission.PULL_REQUESTS))
        statements.reset()
        await run_service.create(
            a_run("run-1", reads=self.reads(1), writes=[a_pull_request()], customer_ref=RUN_CUSTOMER, request=1)
        )
        few = statements.count
        statements.reset()

        await run_service.create(
            a_run("run-2", reads=self.reads(100), writes=[a_pull_request()], customer_ref=RUN_CUSTOMER, request=2)
        )

        assert few > 0
        assert statements.count == few

    async def test_a_run_is_read_back_with_as_many_statements_for_one_read_as_for_a_hundred(
        self, run_service: DevOpsAgentService, statements: StatementCount
    ) -> None:
        """Check that reading back a run of 100 reads runs as many statements as a run of one read.

        Args:
            run_service (DevOpsAgentService): The service that records runs.
            statements (StatementCount): The counter of the statements run.
        """
        await run_service.create(a_run("run-1", reads=self.reads(1), request=1))
        await run_service.create(a_run("run-2", reads=self.reads(100), request=2))
        statements.reset()
        await run_service.get(RecordId(value="run-1"))
        few = statements.count
        statements.reset()

        await run_service.get(RecordId(value="run-2"))

        assert few > 0
        assert statements.count == few
