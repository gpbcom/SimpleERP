from __future__ import annotations

import logging
from typing import Awaitable, Callable, Dict, List, Union

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.copy.company_source import CompanySourceRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.source import CompanySource


class TestUnsupportedOperations:
    """The tests of the operations that the company source repository does not support."""

    @pytest.mark.parametrize("name", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, database: Database, sources: CompanySourceRepository, caplog: pytest.LogCaptureFixture, name: str
    ) -> None:
        """Check that each unsupported operation raises the not supported error and logs at ``ERROR``.

        Args:
            database (Database): The open database of the test.
            sources (CompanySourceRepository): The repository of the company sources.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            name (str): The unsupported operation that is called.
        """
        repository = CompanySourceRepository(database, logging.getLogger("tests.company_source_repository"))
        calls: Dict[str, Callable[[], Awaitable[Union[CompanySource, List[CompanySource], None]]]] = {
            "create": lambda: repository.create(NoPayload()),
            "update": lambda: repository.update(CompanyId(value="C-1"), NoPayload()),
            "delete": lambda: repository.delete(CompanyId(value="C-1")),
            "list": lambda: repository.list(NoPayload()),
        }

        with (
            caplog.at_level(logging.DEBUG, logger="tests.company_source_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[name]()

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_refused_delete_keeps_the_source(self, sources: CompanySourceRepository) -> None:
        """Check that a refused ``delete`` leaves the source of the seeded company as it was.
        Args:
            sources (CompanySourceRepository): The repository of the company sources.
        """
        before = await sources.read(CompanyId(value="C-laptop-seeded"))

        with pytest.raises(SEOperationNotSupportedError):
            await sources.delete(CompanyId(value="C-laptop-seeded"))

        assert await sources.read(CompanyId(value="C-laptop-seeded")) == before
