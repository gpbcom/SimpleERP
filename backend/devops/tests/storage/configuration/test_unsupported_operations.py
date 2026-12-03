from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.configuration.configuration import ConfigurationRepository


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
