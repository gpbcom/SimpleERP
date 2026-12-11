from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId


class TestRequestVoteUnsupportedOperations:
    """The tests of the operations that ``RequestVoteRepository`` does not offer."""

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
        logger = logging.getLogger("tests.request_vote_repository")
        repository = RequestVoteRepository(database, logger)
        key = (7, CompanyId(value="company-1"))
        calls = {
            "update": repository.update(key, NoPayload()),
            "delete": repository.delete(key),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.request_vote_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]

        assert any(record.levelno == logging.ERROR for record in caplog.records)
