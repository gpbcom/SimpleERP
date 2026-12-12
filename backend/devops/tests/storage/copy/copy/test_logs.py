from __future__ import annotations

import logging
from datetime import UTC, datetime
from typing import Awaitable, Callable, Dict, List, Union

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.internals.enums import CopyRecord
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import CopyTool, ReadOutcome
from erp_models.records.copy.masked import MaskedCopy
from erp_models.records.copy.read import CopyRead
from tests.storage.copy.copy.helpers import a_copy


class TestCopyRepositoryLogs:
    """The tests of what the copy repository logs."""

    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Select the log records that the service itself wrote.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.

        Returns:
            List[logging.LogRecord]: The captured records whose logger name starts with ``erp_devops``.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def assert_starts(self, caplog: pytest.LogCaptureFixture) -> None:
        """Check that the first captured record is an ``INFO`` line that starts with ``Start``.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        first = self.own(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    @pytest.mark.parametrize("name", ["create", "read", "read-part", "create-read", "list-reads", "read-read"])
    async def test_a_public_method_starts_with_an_info_start_line(
        self, copies: CopyRepository, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        """Check that each public method of the repository first logs an ``INFO`` line that starts with ``Start``.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            name (str): The public method that is called.
        """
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
            "create": lambda: copies.create(a_copy()),
            "read": lambda: copies.read(run),
            "read-part": lambda: copies.read(record=CopyRecord.PART, run_id=run, tool=CopyTool.COPY_LOGS, page=None),
            "create-read": lambda: copies.create(read),
            "list-reads": lambda: copies.list(record=CopyRecord.READ, run_id=run),
            "read-read": lambda: copies.read(record=CopyRecord.READ, run_id=run),
        }
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            await calls[name]()
        self.assert_starts(caplog)

    @pytest.mark.parametrize("operation", ["update", "delete", "list"])
    async def test_an_unsupported_operation_logs_its_start_line_then_is_refused(
        self, copies: CopyRepository, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that a refused operation first logs an ``INFO`` line that starts with ``Start``.

        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The unsupported operation that is called.
        """
        calls: Dict[str, Callable[[], Awaitable[Union[MaskedCopy, List[MaskedCopy], None]]]] = {
            "update": lambda: copies.update(RecordId(value="run-1"), NoPayload()),
            "delete": lambda: copies.delete(RecordId(value="run-1")),
            "list": lambda: copies.list(NoPayload()),
        }
        caplog.clear()
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
        self.assert_starts(caplog)

    @pytest.mark.parametrize("operation", ["update", "delete", "list"])
    async def test_an_unsupported_operation_is_logged_at_error(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that a refused ``update``, ``delete`` or ``list`` raises the not supported error and logs at ``ERROR``.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The unsupported operation that is called.
        """
        repository = CopyRepository(database, logging.getLogger("tests.copy_repository"))
        calls: Dict[str, Callable[[], Awaitable[Union[MaskedCopy, List[MaskedCopy], None]]]] = {
            "update": lambda: repository.update(RecordId(value="run-1"), NoPayload()),
            "delete": lambda: repository.delete(RecordId(value="run-1")),
            "list": lambda: repository.list(NoPayload()),
        }
        with (
            caplog.at_level(logging.DEBUG, logger="tests.copy_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]()

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_no_message_holds_a_company_or_a_value_read_from_a_copy(
        self, copies: CopyRepository, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that no log message holds the company or a value of the copy that is saved and read.
        Args:
            copies (CopyRepository): The repository of the copies of the test database.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            await copies.create(a_copy())
            await copies.read(RecordId(value="run-1"))
            await copies.read(
                record=CopyRecord.PART, run_id=RecordId(value="run-1"), tool=CopyTool.COPY_BROWSE, page="customers"
            )
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in ("C-laptop-seeded", "CU-1", "one line", "invoice.failed"):
            assert value not in text
