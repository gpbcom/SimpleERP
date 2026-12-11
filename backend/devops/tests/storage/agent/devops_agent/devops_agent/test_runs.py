from __future__ import annotations

import asyncio
import logging
from datetime import UTC, datetime
from decimal import Decimal
from typing import List

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.exceptions import (
    SEDevOpsAgentRunAlreadyStoredError,
    SEDevOpsAgentRunStorageError,
)
from erp_devops.storage.bases.database import Database
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WorkKind, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite
from tests.storage.agent.devops_agent.helpers import a_run, file_reads


class TestDevOpsAgentRunRecords:
    """The tests of the runs that the agent repository stores and reads."""

    def ours(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Select the log records that the service itself wrote.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.

        Returns:
            List[logging.LogRecord]: The captured records whose logger name starts with ``erp_devops``.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def test_the_refusals_are_agent_run_storage_errors(self) -> None:
        """Check that the already stored error is a kind of agent run storage error."""
        assert issubclass(SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunStorageError)

    async def test_an_added_run_is_found_by_its_number(self, database: Database) -> None:
        """Check that creating a run returns it and that reading it by its identifier gives the same run.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        run = a_run()

        assert await repository.create(run) == run

        assert await repository.read(RecordId(value="run-1")) == run

    async def test_an_unknown_run_is_not_found(self, database: Database) -> None:
        """Check that reading a run that was never stored gives ``None``.
        Args:
            database (Database): The open database of the test.
        """
        assert await DevOpsAgentRepository(database).read(RecordId(value="run-1")) is None

    async def test_every_field_of_a_run_is_kept(self, database: Database) -> None:
        """Check that a run with every optional field set is read back equal, a long cost included.
        Args:
            database (Database): The open database of the test.
        """
        run = a_run(
            customer_ref=RecordId(value="cust-1"),
            cost_usd=Decimal("0.123456789"),
            requested_at=datetime(2026, 11, 10, 9, 0, tzinfo=UTC),
            user_ticket_at=datetime(2026, 11, 10, 15, 0, tzinfo=UTC),
            released_at=datetime(2026, 11, 13, 9, 0, tzinfo=UTC),
            approved_first_time=True,
            first_candidate_passed=False,
            revision=True,
            candidates_rejected=2,
            spec_checks_run=5,
            spec_checks_passed=4,
            work_kind=WorkKind.FEATURE,
        )
        await DevOpsAgentRepository(database).create(run)

        assert await DevOpsAgentRepository(database).read(RecordId(value="run-1")) == run

    async def test_the_reads_and_the_writes_are_kept_in_order(self, database: Database) -> None:
        """Check that the reads and the writes of a run come back in the order they were given, accents included.
        Args:
            database (Database): The open database of the test.
        """
        reads = [
            DevOpsAgentRead(target=ReadTarget.MASKED_COPY, reference="copy-9", customer_ref=RecordId(value="cust-1")),
            DevOpsAgentRead(target=ReadTarget.SPECS, reference="docs/a.md"),
            DevOpsAgentRead(target=ReadTarget.REPOSITORY, reference="café.py"),
        ]
        writes = [
            DevOpsAgentWrite(kind=WriteKind.PULL_REQUEST, reference="pull/2"),
            DevOpsAgentWrite(kind=WriteKind.BRANCH, reference="agent/b"),
        ]
        run = a_run(reads=reads, writes=writes)
        await DevOpsAgentRepository(database).create(run)

        found = await DevOpsAgentRepository(database).read(RecordId(value="run-1"))

        assert found is not None
        assert found.reads == reads
        assert found.writes == writes

    async def test_the_same_run_stored_twice_is_refused(self, database: Database) -> None:
        """Check that storing a run with an identifier that exists raises the already stored error.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run())

        with pytest.raises(SEDevOpsAgentRunAlreadyStoredError):
            await repository.create(a_run())

    async def test_a_refused_run_leaves_the_first_one_as_it_was(self, database: Database) -> None:
        """Check that a refused second run does not change the reads of the first one.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        first = a_run(reads=file_reads(2))
        await repository.create(first)

        with pytest.raises(SEDevOpsAgentRunAlreadyStoredError):
            await repository.create(a_run(reads=file_reads(5)))

        assert await repository.list(7) == [first]

    async def test_the_same_run_sent_at_once_is_stored_once(self, database: Database) -> None:
        """Check that five concurrent stores of one run give one stored run and four already stored errors.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        run = a_run(reads=file_reads(3))

        outcomes = await asyncio.gather(*[repository.create(run) for _ in range(5)], return_exceptions=True)

        refusals = [outcome for outcome in outcomes if isinstance(outcome, SEDevOpsAgentRunAlreadyStoredError)]
        assert len(refusals) == 4
        assert sum(1 for outcome in outcomes if isinstance(outcome, DevOpsAgentRun)) == 1
        assert await repository.list(7) == [run]

    async def test_runs_of_one_request_are_listed_in_stored_order(self, database: Database) -> None:
        """Check that the runs of a request are listed in the order they were stored, not by identifier.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        for run_id in ("run-3", "run-1", "run-2"):
            await repository.create(a_run(run_id=run_id))

        assert [run.run_id.value for run in await repository.list(7)] == ["run-3", "run-1", "run-2"]

    async def test_only_the_runs_of_the_request_asked_are_listed(self, database: Database) -> None:
        """Check that listing a request leaves out the runs of the other requests.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run(run_id="run-1", request=7))
        await repository.create(a_run(run_id="run-2", request=8))

        assert [run.run_id.value for run in await repository.list(8)] == ["run-2"]

    async def test_a_request_without_runs_lists_none(self, database: Database) -> None:
        """Check that a request that has no run gives an empty list.
        Args:
            database (Database): The open database of the test.
        """
        assert await DevOpsAgentRepository(database).list(7) == []

    async def test_listed_runs_keep_their_own_reads(self, database: Database) -> None:
        """Check that each listed run has its own reads and not those of another run.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run(run_id="run-1", reads=file_reads(2)))
        await repository.create(a_run(run_id="run-2", reads=file_reads(4)))

        assert [len(run.reads) for run in await repository.list(7)] == [2, 4]

    @pytest.mark.parametrize("operation", ["create", "read", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that the first log record of each run method is an ``INFO`` line that starts with ``Start``.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The name of the public method that is called.
        """
        repository = DevOpsAgentRepository(database)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "create":
                    await repository.create(a_run())
                case "read":
                    await repository.read(RecordId(value="run-1"))
                case _:
                    await repository.list(7)

        first = self.ours(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")
