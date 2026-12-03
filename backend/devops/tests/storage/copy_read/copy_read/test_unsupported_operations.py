from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.copy_read.copy_read import CopyReadRepository
from tests.storage.copy_read.copy_read.helpers import a_read


class TestUnsupportedOperations:
    @pytest.mark.parametrize("name", ["read", "update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        logger = logging.getLogger("tests.copy_read_repository")
        repository = CopyReadRepository(tmp_path / "audit.jsonl", logger)
        calls = {
            "read": repository.read("run-1"),
            "update": repository.update("run-1", NoPayload()),
            "delete": repository.delete("run-1"),
        }
        for other, call in calls.items():
            if other != name:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.copy_read_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[name]

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_refused_delete_keeps_the_record(self, tmp_path: Path) -> None:
        repository = CopyReadRepository(tmp_path / "audit.jsonl")
        await repository.create(a_read())

        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete("run-1")

        assert await repository.list(None) == [a_read()]
