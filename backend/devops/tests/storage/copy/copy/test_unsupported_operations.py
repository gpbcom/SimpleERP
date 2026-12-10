from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.copy.copy import CopyRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from tests.storage.copy.copy.helpers import a_copy


class TestUnsupportedOperations:
    @pytest.mark.parametrize("name", ["update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        logger = logging.getLogger("tests.copy_repository")
        repository = CopyRepository(tmp_path / "copies", tmp_path / "audit.jsonl", logger)
        calls = {
            "update": repository.update(RecordId(value="run-1"), NoPayload()),
            "delete": repository.delete(RecordId(value="run-1")),
            "list": repository.list(NoPayload()),
        }
        for other, call in calls.items():
            if other != name:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.copy_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[name]

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_refused_delete_keeps_the_copy(self, tmp_path: Path) -> None:
        repository = CopyRepository(tmp_path / "copies", tmp_path / "audit.jsonl")
        await repository.create(a_copy())

        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete(RecordId(value="run-1"))

        assert await repository.read(RecordId(value="run-1")) == a_copy()
