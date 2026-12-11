from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestUnsupportedOperations:
    """The tests of the logs of the operations the budget repository does not support."""

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_is_refused_and_logged_at_error(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that updating or deleting raises ``SEOperationNotSupportedError`` and logs at ``ERROR`` level.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The captured logs.
            operation (str): The unsupported operation called.
        """
        logger = logging.getLogger("tests.budget_repository")
        repository = BudgetRepository(database, logger)
        calls = {
            "update": repository.update(7, NoPayload()),
            "delete": repository.delete(7),
        }
        for other, call in calls.items():
            if other != operation:
                call.close()

        with (
            caplog.at_level(logging.DEBUG, logger="tests.budget_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await calls[operation]

        assert any(record.levelno == logging.ERROR for record in caplog.records)
