from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.company_source.company_source import CompanySourceRepository


class TestUnsupportedOperations:
    @pytest.mark.parametrize("name", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        logger = logging.getLogger("tests.company_source_repository")
        repository = CompanySourceRepository(tmp_path / "source", logger)
        calls = {
            "create": repository.create(NoPayload()),
            "update": repository.update("C-1", NoPayload()),
            "delete": repository.delete("C-1"),
            "list": repository.list(NoPayload()),
        }
        for other, call in calls.items():
            if other != name:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.company_source_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[name]

        assert any(record.levelno == logging.ERROR for record in caplog.records)
