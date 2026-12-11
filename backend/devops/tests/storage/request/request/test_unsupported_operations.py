from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.request import RequestRepository
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import a_record


class TestUnsupportedOperations:
    """The tests of the operations that ``RequestRepository`` does not offer."""

    @pytest.mark.parametrize("operation", ["delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that ``delete`` raises ``SEOperationNotSupportedError`` and logs an ``ERROR`` line.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The captured logs of the test.
            operation (str): The operation called.
        """
        logger = logging.getLogger("tests.request_repository")
        repository = RequestRepository(database, logger)
        await repository.create(a_record())

        with (
            caplog.at_level(logging.DEBUG, logger="tests.request_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await getattr(repository, operation)(RecordId(value="sub-1"))

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_refused_delete_keeps_the_record(self, database: Database) -> None:
        """Check that a refused ``delete`` leaves the record stored.

        Args:
            database (Database): The open database of the test.
        """
        repository = RequestRepository(database)
        record = a_record()
        await repository.create(record)

        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete(RecordId(value="sub-1"))

        assert await repository.read(RecordId(value="sub-1")) == record
