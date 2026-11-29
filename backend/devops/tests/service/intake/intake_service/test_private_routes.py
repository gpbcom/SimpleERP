from __future__ import annotations

import pytest

from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.requests.enums import RequestState
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.service.intake.intake_service.helpers import (
    ADVISORIES_PATH,
    ADVISORY_ID,
    ISSUES_PATH,
    SECURITY_TEXT,
    a_submission,
    posts_to,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestPrivateRoutes:
    @pytest.mark.parametrize(
        ("security", "text"),
        [(True, "The login page shows an error."), (False, SECURITY_TEXT)],
        ids=["flagged-by-the-reporter", "matching-a-security-term"],
    )
    async def test_a_security_report_goes_to_one_private_advisory(
        self,
        service: IntakeService,
        github_server: StandInServer,
        records: IntakeRecordRepository,
        security: bool,
        text: str,
    ) -> None:
        receipt = await service.submit(a_submission("sub-0060", text=text, security=security))

        assert len(posts_to(github_server, ADVISORIES_PATH)) == 1
        assert posts_to(github_server, ISSUES_PATH) == []
        record = records.load("sub-0060")
        assert record is not None
        assert record.route == IntakeRoute.PRIVATE_ADVISORY
        assert record.advisory_id == ADVISORY_ID
        assert receipt.status == RequestState.RECEIVED

    async def test_a_health_company_without_a_certified_model_makes_no_github_request(
        self, service: IntakeService, github_server: StandInServer, records: IntakeRecordRepository
    ) -> None:
        receipt = await service.submit(a_submission("sub-0061", company_sectors=["SC09"]))

        assert github_server.requests == []
        record = records.load("sub-0061")
        assert record is not None
        assert record.route == IntakeRoute.PERSON
        assert record.filed is True
        assert receipt.status == RequestState.RECEIVED

    async def test_a_health_company_wins_over_a_security_report(
        self, service: IntakeService, github_server: StandInServer, records: IntakeRecordRepository
    ) -> None:
        await service.submit(a_submission("sub-0062", text=SECURITY_TEXT, security=True, company_sectors=["SC09"]))

        assert github_server.requests == []
        record = records.load("sub-0062")
        assert record is not None
        assert record.route == IntakeRoute.PERSON
