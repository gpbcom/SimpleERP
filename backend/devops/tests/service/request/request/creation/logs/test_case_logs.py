from __future__ import annotations

import logging
from typing import List

import pytest

from erp_devops.service.request.request import RequestService
from erp_models.records.request.enums import RequestKind
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.service.request.request.helpers import a_submission
from tests.service.request.status.logs.log_reader import LogReader
from tests.support.stand_in.stand_in_server import StandInServer


class TestCaseLogs:
    MODULE = "erp_devops.service.request.request"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize(
        ("security", "sectors", "route"),
        [
            (False, [], IntakeRoute.PUBLIC_ISSUE),
            (True, [], IntakeRoute.PRIVATE_ADVISORY),
            (False, ["SC09"], IntakeRoute.PERSON),
        ],
        ids=["public-issue", "private-advisory", "person"],
    )
    async def test_a_submission_logs_one_info_line_naming_its_route(
        self,
        service: RequestService,
        github_server: StandInServer,
        reader: LogReader,
        security: bool,
        sectors: List[str],
        route: IntakeRoute,
    ) -> None:
        await service.create(a_submission(security=security, company_sectors=sectors))

        assert reader.starts(self.MODULE, "create")
        assert any(route.value.replace("-", " ") in line for line in reader.infos(self.MODULE))

    @pytest.mark.parametrize("kind", list(RequestKind), ids=lambda kind: kind.value)
    async def test_a_submission_logs_one_info_line_naming_its_kind(
        self, service: RequestService, github_server: StandInServer, reader: LogReader, kind: RequestKind
    ) -> None:
        await service.create(a_submission(kind=kind))

        assert any(kind.value in line for line in reader.infos(self.MODULE))
