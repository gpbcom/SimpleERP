from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId


class TestUnsupportedOperations:
    @pytest.mark.parametrize("name", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        logger = logging.getLogger("tests.company_source_repository")
        repository = CompanySourceRepository(tmp_path / "source", logger)
        calls = {
            "create": repository.create(NoPayload()),
            "update": repository.update(CompanyId(value="C-1"), NoPayload()),
            "delete": repository.delete(CompanyId(value="C-1")),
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
