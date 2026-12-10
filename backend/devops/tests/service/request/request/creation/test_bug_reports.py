from __future__ import annotations

from time import monotonic

from erp_devops.service.request.request import RequestService
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.service.request.request.helpers import (
    ISSUE_ID,
    ISSUES_PATH,
    PERSONAL_VALUES,
    SUB_ISSUES_PATH,
    a_screenshot,
    a_submission,
    json_of,
    labels_of,
    posts_to,
    text_sent,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestBugReports:
    async def test_a_bug_files_one_feature_then_one_ticket_then_the_link(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission())

        issues = posts_to(github_server, ISSUES_PATH)
        assert len(issues) == 2
        assert labels_of(issues[0]) == ["USER"]
        assert sorted(labels_of(issues[1])) == ["USER-REPORTED-BUG", "needs-maintainer-approval"]
        links = posts_to(github_server, SUB_ISSUES_PATH)
        assert len(links) == 1
        assert json_of(links[0]) == {"sub_issue_id": ISSUE_ID}
        assert github_server.requests.index(links[0]) > github_server.requests.index(issues[1])

    async def test_nothing_personal_is_sent_to_github(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission())

        sent = text_sent(github_server)
        assert "invoices fail" in sent.lower()
        for value in PERSONAL_VALUES:
            assert value not in sent

    async def test_the_ticket_body_carries_the_submission_id_as_reference(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission("sub-0042"))

        ticket = posts_to(github_server, ISSUES_PATH)[1]
        assert "sub-0042" in str(json_of(ticket)["body"])

    async def test_the_request_returned_is_received_with_the_submission_id_as_reference(
        self, service: RequestService
    ) -> None:
        item = await service.create(a_submission("sub-0044"))

        assert str(item.reference) == "sub-0044"
        assert item.status == RequestState.RECEIVED
        assert item.kind == RequestKind.BUG
        assert item.private is False

    async def test_the_request_returned_is_the_one_get_shows(self, service: RequestService) -> None:
        item = await service.create(a_submission("sub-0047"))

        assert await service.get(RecordId(value="sub-0047")) == item

    async def test_the_record_is_saved_filed_on_the_public_route(
        self, service: RequestService, requests: RequestRepository
    ) -> None:
        await service.create(a_submission("sub-0045"))

        record = await requests.read(RecordId(value="sub-0045"))
        assert record is not None
        assert record.route == IntakeRoute.PUBLIC_ISSUE
        assert record.filed is True
        assert record.sub_issue_linked is True

    async def test_the_whole_call_completes_within_five_seconds(self, service: RequestService) -> None:
        started = monotonic()

        await service.create(a_submission("sub-0046", screenshot=a_screenshot()))

        assert monotonic() - started < 5
