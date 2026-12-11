from __future__ import annotations

import logging

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    """The tests of the operations the audit repository does not offer."""

    async def attempt(self, repository: AuditRepository, operation: str) -> None:
        """Call ``update`` or ``delete`` of the repository on an identifier made of zeros.

        Args:
            repository (AuditRepository): The repository to call.
            operation (str): ``update`` to call ``update``, anything else to call ``delete``.
        """
        if operation == "update":
            await repository.update(RecordId(value="0" * 32), NoPayload())
        else:
            await repository.delete(RecordId(value="0" * 32))

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(
        self, database: Database, operation: str
    ) -> None:
        """Check that ``update`` and ``delete`` raise the operation not supported error.

        Args:
            database (Database): The open database of the test.
            operation (str): The operation attempted, ``update`` or ``delete``.
        """
        repository = AuditRepository(database)

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_a_refused_operation_is_logged_at_error(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that a refused operation writes an ``ERROR`` record to the logger of the repository.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            operation (str): The operation attempted, ``update`` or ``delete``.
        """
        logger = logging.getLogger("tests.audit_repository")
        repository = AuditRepository(database, logger)

        with (
            caplog.at_level(logging.DEBUG, logger="tests.audit_repository"),
            pytest.raises(SEOperationNotSupportedError),
        ):
            await self.attempt(repository, operation)

        assert any(record.levelno == logging.ERROR for record in caplog.records)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that an unsupported operation writes the ``INFO`` start line first, then raises the refusal.

        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The captured log records.
            operation (str): The operation attempted, ``update`` or ``delete``.
        """
        repository = AuditRepository(database)

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

        first = next(record for record in caplog.records if record.name.startswith("erp_devops"))
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")
