from __future__ import annotations

from typing import List

import pytest

from erp_devops.service.request.request import RequestService
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.triage.targets import TriageTargetsConfig
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestState
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.service.request.request.helpers import (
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
        ("security", "text", "examples"),
        [
            (True, "The login page shows an error.", []),
            (False, SECURITY_TEXT, []),
            (False, "The login page shows an error.", [SECURITY_TEXT]),
            (False, "A DATA LEAK on the login page", []),
        ],
        ids=["flagged-by-the-reporter", "term-in-the-text", "term-in-an-example", "term-in-any-case"],
    )
    async def test_a_security_report_goes_to_one_private_advisory(
        self,
        service: RequestService,
        github_server: StandInServer,
        requests: RequestRepository,
        security: bool,
        text: str,
        examples: List[str],
    ) -> None:
        item = await service.create(a_submission("sub-0060", text=text, security=security, examples=examples))

        assert len(posts_to(github_server, ADVISORIES_PATH)) == 1
        assert posts_to(github_server, ISSUES_PATH) == []
        record = await requests.read(RecordId(value="sub-0060"))
        assert record is not None
        assert record.route == IntakeRoute.PRIVATE_ADVISORY
        assert record.advisory_id == ADVISORY_ID
        assert item.status == RequestState.RECEIVED

    async def test_a_report_flagged_as_security_is_returned_private_with_no_text_and_no_issue(
        self, service: RequestService
    ) -> None:
        item = await service.create(a_submission("sub-0063", security=True))

        assert (item.private, item.text, item.issue) == (True, None, None)
        assert await service.get(RecordId(value="sub-0063")) == item

    async def test_an_ordinary_report_is_a_public_issue_and_no_advisory(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        await service.create(a_submission("sub-0064", text="The total is shown in the wrong colour"))

        assert posts_to(github_server, ADVISORIES_PATH) == []
        record = await requests.read(RecordId(value="sub-0064"))
        assert record is not None
        assert record.route == IntakeRoute.PUBLIC_ISSUE

    async def test_a_health_company_without_a_certified_model_makes_no_github_request(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        item = await service.create(a_submission("sub-0061", company_sectors=["SC09"]))

        assert github_server.requests == []
        record = await requests.read(RecordId(value="sub-0061"))
        assert record is not None
        assert record.route == IntakeRoute.PERSON
        assert record.filed is True
        assert item.status == RequestState.RECEIVED

    async def test_a_health_company_wins_over_a_security_report(
        self, service: RequestService, github_server: StandInServer, requests: RequestRepository
    ) -> None:
        await service.create(a_submission("sub-0062", text=SECURITY_TEXT, security=True, company_sectors=["SC09"]))

        assert github_server.requests == []
        record = await requests.read(RecordId(value="sub-0062"))
        assert record is not None
        assert record.route == IntakeRoute.PERSON

    async def test_a_company_of_another_sector_is_not_left_to_a_person(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        await service.create(a_submission("sub-0065", company_sectors=["SC01"]))

        record = await requests.read(RecordId(value="sub-0065"))
        assert record is not None
        assert record.route == IntakeRoute.PUBLIC_ISSUE

    @pytest.mark.parametrize(
        ("security", "route"),
        [(False, IntakeRoute.PUBLIC_ISSUE), (True, IntakeRoute.PRIVATE_ADVISORY)],
    )
    async def test_a_health_company_follows_the_usual_routes_with_an_hds_certified_path(
        self,
        intake_config: IntakeConfig,
        github_config: GithubAppConfig,
        requests: RequestRepository,
        security: bool,
        route: IntakeRoute,
    ) -> None:
        certified = intake_config.model_copy(update={"hds_certified_model_path": True})
        service = RequestService(certified, github_config, TriageTargetsConfig())

        await service.create(a_submission("sub-0066", security=security, company_sectors=["SC09"]))

        record = await requests.read(RecordId(value="sub-0066"))
        assert record is not None
        assert record.route == route

    async def test_the_health_sectors_come_from_the_configuration(
        self, intake_config: IntakeConfig, github_config: GithubAppConfig, requests: RequestRepository
    ) -> None:
        configured = intake_config.model_copy(update={"health_sectors": ["SC12"]})
        service = RequestService(configured, github_config, TriageTargetsConfig())

        await service.create(a_submission("sub-0067", company_sectors=["SC12"]))
        await service.create(a_submission("sub-0068", company_sectors=["SC09"]))

        left = await requests.read(RecordId(value="sub-0067"))
        filed = await requests.read(RecordId(value="sub-0068"))
        assert left is not None
        assert filed is not None
        assert left.route == IntakeRoute.PERSON
        assert filed.route == IntakeRoute.PUBLIC_ISSUE
