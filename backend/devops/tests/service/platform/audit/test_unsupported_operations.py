from __future__ import annotations

import logging

import pytest

from erp_devops.service.platform.audit import AuditService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    async def attempt(self, service: AuditService, operation: str) -> None:
        if operation == "create":
            await service.create(NoPayload())
        elif operation == "update":
            await service.update(RecordId(value="0" * 32), NoPayload())
        else:
            await service.delete(RecordId(value="0" * 32))

    @pytest.mark.parametrize("operation", ["create", "update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, audit_service: AuditService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(audit_service, operation)

    @pytest.mark.parametrize("operation", ["create", "update", "delete"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, caplog: pytest.LogCaptureFixture, audit_service: AuditService, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(audit_service, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
