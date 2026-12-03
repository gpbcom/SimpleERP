from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.audit.audit import AuditRepository


class TestUnsupportedOperations:
    async def attempt(self, repository: AuditRepository, operation: str) -> None:
        if operation == "update":
            await repository.update("0" * 32, NoPayload())
        else:
            await repository.delete("0" * 32)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(self, tmp_path: Path, operation: str) -> None:
        repository = AuditRepository(tmp_path / "store.jsonl")

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_a_refused_operation_is_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        logger = logging.getLogger("tests.audit_repository")
        repository = AuditRepository(tmp_path / "store.jsonl", logger)

        with (
            caplog.at_level(logging.DEBUG, logger="tests.audit_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await self.attempt(repository, operation)

        assert any(record.levelno == logging.ERROR for record in caplog.records)
