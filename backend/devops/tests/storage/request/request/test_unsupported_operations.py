from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.request.request import RequestRepository
from tests.storage.request.request.helpers import a_record


class TestUnsupportedOperations:
    @pytest.mark.parametrize("operation", ["delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        logger = logging.getLogger("tests.request_repository")
        repository = RequestRepository(tmp_path, logger)
        await repository.create(a_record())

        with (
            caplog.at_level(logging.DEBUG, logger="tests.request_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await getattr(repository, operation)("sub-1")

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_refused_delete_keeps_the_record(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        record = a_record()
        await repository.create(record)

        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete("sub-1")

        assert await repository.read("sub-1") == record
