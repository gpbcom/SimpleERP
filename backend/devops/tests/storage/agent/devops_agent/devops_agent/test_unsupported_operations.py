from __future__ import annotations

import logging

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    """The tests of the operations that the agent repository does not support."""

    async def attempt(self, repository: DevOpsAgentRepository, operation: str) -> None:
        """Call the operation on a run, to see how the repository refuses it.

        Args:
            repository (DevOpsAgentRepository): The repository under test.
            operation (str): The operation, ``update`` or any other value for ``delete``.
        """
        if operation == "update":
            await repository.update(RecordId(value="run-1"), NoPayload())
        else:
            await repository.delete(RecordId(value="run-1"))

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that ``update`` and ``delete`` raise the not supported error and that an ``ERROR`` record is logged.
        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The unsupported operation, ``update`` or ``delete``.
        """
        logger = logging.getLogger("tests.devops_agent_repository")
        repository = DevOpsAgentRepository(database, logger)

        with (
            caplog.at_level(logging.DEBUG, logger="tests.devops_agent_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await self.attempt(repository, operation)

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that a refused ``update`` or ``delete`` first logs an ``INFO`` line that starts with ``Start``.
        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The unsupported operation, ``update`` or ``delete``.
        """
        repository = DevOpsAgentRepository(database)

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

        first = next(record for record in caplog.records if record.name.startswith("erp_devops"))
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")
