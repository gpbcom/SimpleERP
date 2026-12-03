from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository


class TestUnsupportedOperations:
    async def attempt(self, repository: DevopsAgentRunRepository, operation: str) -> None:
        if operation == "update":
            await repository.update("run-1", NoPayload())
        else:
            await repository.delete("run-1")

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(self, tmp_path: Path, operation: str) -> None:
        repository = DevopsAgentRunRepository(tmp_path / "store.jsonl")

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_a_refused_operation_is_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        logger = logging.getLogger("tests.agent_run_repository")
        repository = DevopsAgentRunRepository(tmp_path / "store.jsonl", logger)

        with (
            caplog.at_level(logging.DEBUG, logger="tests.agent_run_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await self.attempt(repository, operation)

        assert any(record.levelno == logging.ERROR for record in caplog.records)
