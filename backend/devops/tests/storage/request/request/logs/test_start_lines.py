from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.request.request import RequestRepository
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from erp_models.records.request.intake.query import IntakeRecordQuery
from tests.service.request.status.logs.log_reader import LogReader
from tests.storage.request.request.helpers import TEXT, a_record


class TestRequestRepositoryLogs:
    MODULE = "erp_devops.storage.request.request"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize("operation", ["create", "read", "update", "delete", "list"])
    async def test_every_public_method_starts_with_an_info_line(
        self, tmp_path: Path, reader: LogReader, operation: str
    ) -> None:
        repository = RequestRepository(tmp_path)
        key = RecordId(value="sub-1")
        await repository.create(a_record())
        reader.caplog.clear()

        match operation:
            case "create":
                await repository.create(a_record("sub-2"))
            case "read":
                await repository.read(key)
            case "update":
                await repository.update(key, a_record())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.delete(key)
            case "list":
                await repository.list(IntakeRecordQuery())

        assert reader.starts(self.MODULE, operation)

    async def test_no_message_holds_the_text_of_a_request_or_its_company(
        self, tmp_path: Path, reader: LogReader
    ) -> None:
        repository = RequestRepository(tmp_path)
        await repository.create(a_record())
        await repository.read(RecordId(value="sub-1"))
        await repository.list(IntakeRecordQuery())

        everything = reader.everything()
        for private in (TEXT, "Acme", "Ada", "sub-1"):
            assert private not in everything
