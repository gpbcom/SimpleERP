from __future__ import annotations

import logging
from pathlib import Path
from typing import Awaitable, Callable, Dict, List, Union

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource
from tests.storage.copy.company_source.helpers import a_repository


class TestCompanySourceRepositoryLogs:
    def own(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    def assert_starts(self, caplog: pytest.LogCaptureFixture) -> None:
        first = self.own(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")

    async def test_read_starts_with_an_info_start_line(self, tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
        repository = a_repository(tmp_path, "seeded-company")
        with caplog.at_level(logging.DEBUG):
            await repository.read(CompanyId(value="C-laptop-seeded"))
        self.assert_starts(caplog)

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_its_start_line_then_is_refused(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = a_repository(tmp_path)
        calls: Dict[str, Callable[[], Awaitable[Union[CompanySource, List[CompanySource], None]]]] = {
            "create": lambda: repository.create(NoPayload()),
            "update": lambda: repository.update(CompanyId(value="C-1"), NoPayload()),
            "delete": lambda: repository.delete(CompanyId(value="C-1")),
            "list": lambda: repository.list(NoPayload()),
        }
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
        self.assert_starts(caplog)

    async def test_no_message_holds_a_company_or_a_value_read_from_a_source(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        repository = a_repository(tmp_path, "seeded-company")
        with caplog.at_level(logging.DEBUG):
            await repository.read(CompanyId(value="C-laptop-seeded"))
        text = " ".join(record.getMessage() for record in self.own(caplog))
        for value in ("C-laptop-seeded", "Jeanne Martin", "jeanne.martin@example.fr"):
            assert value not in text
