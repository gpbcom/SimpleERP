from __future__ import annotations

import logging
from datetime import UTC, datetime
from pathlib import Path
from typing import Awaitable, Callable, Dict, List, Union

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.masked import MaskedCopy
from erp_models.records.copy.read import CopyRead
from tests.storage.copy.copy.helpers import a_copy, a_repository


class TestCopyRepositoryLogs:
    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def assert_starts(self, caplog: pytest.LogCaptureFixture) -> None:
        first = self.own(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    @pytest.mark.parametrize("name", ["create", "read", "create_copy_read", "list_copy_reads", "read_copy_read"])
    async def test_a_public_method_starts_with_an_info_start_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        repository = a_repository(tmp_path)
        run = RecordId(value="run-1")
        read = CopyRead(
            run_id=run,
            company_id=CompanyId(value="C-laptop-seeded"),
            tool="copy_logs",
            outcome=ReadOutcome.SERVED,
            read_at=datetime(2027, 3, 1, 10, 0, tzinfo=UTC),
            reason=None,
        )
        calls: Dict[str, Callable[[], Awaitable[Union[MaskedCopy, CopyRead, List[CopyRead], None]]]] = {
            "create": lambda: repository.create(a_copy()),
            "read": lambda: repository.read(run),
            "create_copy_read": lambda: repository.create_copy_read(read),
            "list_copy_reads": lambda: repository.list_copy_reads(None),
            "read_copy_read": lambda: repository.read_copy_read(run),
        }
        with caplog.at_level(logging.DEBUG):
            await calls[name]()
        self.assert_starts(caplog)

    @pytest.mark.parametrize("operation", ["update", "delete", "list"])
    async def test_an_unsupported_operation_logs_its_start_line_then_is_refused(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = a_repository(tmp_path)
        calls: Dict[str, Callable[[], Awaitable[Union[MaskedCopy, List[MaskedCopy], None]]]] = {
            "update": lambda: repository.update(RecordId(value="run-1"), NoPayload()),
            "delete": lambda: repository.delete(RecordId(value="run-1")),
            "list": lambda: repository.list(NoPayload()),
        }
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
        self.assert_starts(caplog)

    async def test_no_message_holds_a_company_or_a_value_read_from_a_copy(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        repository = a_repository(tmp_path)
        with caplog.at_level(logging.DEBUG):
            await repository.create(a_copy())
            await repository.read(RecordId(value="run-1"))
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in ("C-laptop-seeded", "CU-1", "one line", "invoice.failed"):
            assert value not in text
