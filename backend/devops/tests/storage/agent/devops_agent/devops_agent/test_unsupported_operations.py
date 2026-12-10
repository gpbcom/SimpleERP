from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        logger = logging.getLogger("tests.devops_agent_repository")
        repository = DevOpsAgentRepository(tmp_path / "runs.jsonl", tmp_path / "rights.jsonl", logger)
        calls = {
            "update": repository.update(RecordId(value="run-1"), NoPayload()),
            "delete": repository.delete(RecordId(value="run-1")),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.devops_agent_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = DevOpsAgentRepository(tmp_path / "runs.jsonl", tmp_path / "rights.jsonl")
        calls = {
            "update": repository.update(RecordId(value="run-1"), NoPayload()),
            "delete": repository.delete(RecordId(value="run-1")),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await calls[operation]

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
