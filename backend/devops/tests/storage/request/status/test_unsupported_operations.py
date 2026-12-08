from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestRequestStatusUnsupportedOperations:
    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        logger = logging.getLogger("tests.request_status_repository")
        repository = RequestStatusRepository(
            tmp_path / "statuses.jsonl", tmp_path / "notices.jsonl", tmp_path / "webhooks.jsonl", logger
        )
        calls = {
            "update": repository.update(7, NoPayload()),
            "delete": repository.delete(7),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.request_status_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]

        assert any(record.levelno == logging.ERROR for record in caplog.records)
