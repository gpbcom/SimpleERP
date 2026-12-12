from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from common_storage_lib.database.exceptions import SEDatabaseNotOpenError
from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import SEDevOpsAgentRunDuplicateError
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.platform.audit.enums import AuditKind
from erp_models.schema.requests.platform.audit.query import AuditQuery
from tests.service.agent.devops_agent.helpers import a_pull_request, a_run, file_reads


class TestDevOpsAgentServiceRunStorage:
    """The tests of how a run and its audit entries are stored together."""

    async def test_a_run_and_its_audit_are_stored_together(
        self, run_service: DevOpsAgentService, audit_service: AuditService
    ) -> None:
        """Check that a stored run is read back unchanged and that its audit holds five entries.

        Args:
            run_service (DevOpsAgentService): The service that records runs.
            audit_service (AuditService): The audit service.
        """
        run = a_run(reads=file_reads(3), writes=[a_pull_request()])

        await run_service.create(run)

        assert await run_service.get(RecordId(value="run-0001")) == run
        assert (await audit_service.list(AuditQuery(run_id=RecordId(value="run-0001")))).total == 5

    async def test_a_run_whose_audit_cannot_be_stored_is_not_stored_either(
        self,
        database: Database,
        database_config: DatabaseConfig,
        secrets_dir: Path,
        devops_agent_repository: DevOpsAgentRepository,
    ) -> None:
        """Check that a run is not stored when its audit repository is on a database that is not open.

        Args:
            database (Database): The open database of the test.
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
            devops_agent_repository (DevOpsAgentRepository): The repository of the agent.
        """
        unopened = Database(database_config, secrets_dir)
        service = DevOpsAgentService(database, devops_agent_repository, AuditRepository(unopened))

        with pytest.raises(SEDatabaseNotOpenError):
            await service.create(a_run(reads=file_reads(2)))

        assert await devops_agent_repository.read(RecordId(value="run-0001")) is None
        assert await devops_agent_repository.list(313) == []
        assert await devops_agent_repository.read(record=AgentRecord.REQUEST_COUNT) == 0

    async def test_the_same_run_sent_twice_at_once_is_stored_and_audited_once(
        self, run_service: DevOpsAgentService, audit_service: AuditService
    ) -> None:
        """Check that of two runs sent at once, one is stored and the other is refused as a duplicate, with one audit.

        Args:
            run_service (DevOpsAgentService): The service that records runs.
            audit_service (AuditService): The audit service.
        """
        run = a_run(reads=file_reads(3))

        outcomes = await asyncio.gather(run_service.create(run), run_service.create(run), return_exceptions=True)

        assert sorted(type(outcome).__name__ for outcome in outcomes) == sorted(
            [DevOpsAgentRun.__name__, SEDevOpsAgentRunDuplicateError.__name__]
        )
        assert await run_service.list(313) == [run]
        assert (await audit_service.list(AuditQuery(kind=AuditKind.RUN_RECORDED))).total == 1
        assert (await audit_service.list(AuditQuery(kind=AuditKind.READ))).total == 3

    async def test_the_same_run_sent_by_many_at_once_is_stored_once(self, run_service: DevOpsAgentService) -> None:
        """Check that of eight identical runs sent at once, one is stored and seven are refused as duplicates.

        Args:
            run_service (DevOpsAgentService): The service that records runs.
        """
        run = a_run(reads=file_reads(2))

        outcomes = await asyncio.gather(*[run_service.create(run) for _ in range(8)], return_exceptions=True)

        assert sum(1 for outcome in outcomes if isinstance(outcome, SEDevOpsAgentRunDuplicateError)) == 7
        assert await run_service.list(313) == [run]
