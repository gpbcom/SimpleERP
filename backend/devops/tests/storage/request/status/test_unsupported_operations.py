from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestRequestStatusUnsupportedOperations:
    """The tests of the operations that ``RequestStatusRepository`` does not offer."""

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that ``update`` and ``delete`` each raise ``SEOperationNotSupportedError`` and log an ``ERROR`` line.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The captured logs of the test.
            operation (str): The operation called.
        """
        logger = logging.getLogger("tests.request_status_repository")
        repository = RequestStatusRepository(database, logger)
        calls = {
            "update": repository.update(7, NoPayload()),
            "delete": repository.delete(7),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.request_status_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]

        assert any(record.levelno == logging.ERROR for record in caplog.records)
