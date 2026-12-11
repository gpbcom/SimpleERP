from __future__ import annotations

import logging
from typing import Tuple

import pytest
from pydantic import JsonValue

from erp_devops.service.github.user.feature import UserFeatureService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.schema.requests.github.issue.filter import IssueFilter
from tests.service.github.user.ticket.ticket.helpers import answer_search
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserFeatureServiceStartLines:
    @pytest.mark.parametrize(
        ("operation", "arguments"),
        [("create", (NoPayload(),)), ("get", (5,)), ("update", (5, NoPayload())), ("delete", (5,))],
    )
    async def test_an_unsupported_operation_logs_its_start_line_first_and_is_refused(
        self,
        service: UserFeatureService,
        caplog: pytest.LogCaptureFixture,
        operation: str,
        arguments: Tuple[JsonValue, ...],
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await getattr(service, operation)(*arguments)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")

    async def test_the_list_logs_its_start_line_first(
        self, service: UserFeatureService, server: StandInServer, caplog: pytest.LogCaptureFixture
    ) -> None:
        answer_search(server, [])

        with caplog.at_level(logging.DEBUG):
            await service.list(IssueFilter())

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
