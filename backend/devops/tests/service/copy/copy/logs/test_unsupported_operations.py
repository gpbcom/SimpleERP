from __future__ import annotations

import pytest

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.masker import Masker
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    """The tests of the operations that ``CopyService`` does not offer."""

    def service(self, copies: CopyRepository, masker: Masker) -> CopyService:
        """Build a copy service on the repository and the masker of the test.

        Args:
            copies (CopyRepository): The copy repository of the test.
            masker (Masker): The masker of the test.

        Returns:
            CopyService: The service under test.
        """
        return CopyService(CopiesConfig(), copies.database, copy_repository=copies, masker=masker)

    async def attempt(self, service: CopyService, operation: str) -> None:
        """Call one operation of the service with a sample payload.

        Args:
            service (CopyService): The service under test.
            operation (str): The operation to call, ``create``, ``update``, ``delete`` or ``list``.
        """
        match operation:
            case "create":
                await service.create(NoPayload())
            case "update":
                await service.update(RecordId(value="R-1"), NoPayload())
            case "delete":
                await service.delete(RecordId(value="R-1"))
            case _:
                await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, copies: CopyRepository, masker: Masker, operation: str
    ) -> None:
        """Check that ``create``, ``update``, ``delete`` and ``list`` each raise ``SEOperationNotSupportedError``.

        Args:
            copies (CopyRepository): The copy repository of the test.
            masker (Masker): The masker of the test.
            operation (str): The operation called.
        """
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(self.service(copies, masker), operation)
