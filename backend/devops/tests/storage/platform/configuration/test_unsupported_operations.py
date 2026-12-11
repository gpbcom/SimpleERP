from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.storage.platform.configuration import ConfigurationRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestConfigurationRepositoryUnsupportedOperations:
    async def attempt(self, repository: ConfigurationRepository, operation: str) -> None:
        match operation:
            case "create":
                await repository.create(NoPayload())
            case "update":
                await repository.update(None, NoPayload())
            case "delete":
                await repository.delete(None)
            case _:
                await repository.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(self, tmp_path: Path, operation: str) -> None:
        repository = ConfigurationRepository(tmp_path / "app.yaml")

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, caplog: pytest.LogCaptureFixture, tmp_path: Path, operation: str
    ) -> None:
        repository = ConfigurationRepository(tmp_path / "app.yaml")

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
