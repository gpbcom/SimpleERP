from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId


class TestRequestVoteUnsupportedOperations:
    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        logger = logging.getLogger("tests.request_vote_repository")
        repository = RequestVoteRepository(tmp_path / "votes.jsonl", logger)
        key = (7, CompanyId(value="company-1"))
        calls = {
            "update": repository.update(key, NoPayload()),
            "delete": repository.delete(key),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.request_vote_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]

        assert any(record.levelno == logging.ERROR for record in caplog.records)
