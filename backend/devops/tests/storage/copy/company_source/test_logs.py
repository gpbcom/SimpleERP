from __future__ import annotations

import logging
from typing import Awaitable, Callable, Dict, List, Union

import pytest

from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class TestCompanySourceRepositoryLogs:
    """The tests of what the company source repository logs."""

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

    async def test_read_starts_with_an_info_start_line(
        self, sources: CompanySourceRepository, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that reading a source logs an ``INFO`` line that starts with ``Start`` first.

        Args:
            sources (CompanySourceRepository): The repository of the company sources.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            await sources.read(CompanyId(value="C-laptop-seeded"))
        self.assert_starts(caplog)

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_its_start_line_then_is_refused(
        self, sources: CompanySourceRepository, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that a refused operation first logs an ``INFO`` line that starts with ``Start``.

        Args:
            sources (CompanySourceRepository): The repository of the company sources.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The unsupported operation that is called.
        """
        repository = sources
        calls: Dict[str, Callable[[], Awaitable[Union[CompanySource, List[CompanySource], None]]]] = {
            "create": lambda: repository.create(NoPayload()),
            "update": lambda: repository.update(CompanyId(value="C-1"), NoPayload()),
            "delete": lambda: repository.delete(CompanyId(value="C-1")),
            "list": lambda: repository.list(NoPayload()),
        }
        caplog.clear()
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
        self.assert_starts(caplog)

    async def test_no_message_holds_a_company_or_a_value_read_from_a_source(
        self, sources: CompanySourceRepository, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that no log message holds the company or the personal values of the source that is read.

        Args:
            sources (CompanySourceRepository): The repository of the company sources.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.clear()
        with caplog.at_level(logging.DEBUG):
            await sources.read(CompanyId(value="C-laptop-seeded"))
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in ("C-laptop-seeded", "Jeanne Martin", "jeanne.martin@example.fr"):
            assert value not in text
