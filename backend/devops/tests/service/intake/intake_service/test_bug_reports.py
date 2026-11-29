from __future__ import annotations

from base64 import b64decode
from io import BytesIO
from time import monotonic

from PIL import Image

from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_receipt import IntakeReceipt
from erp_devops.models.requests.enums import RequestState
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.service.intake.intake_service.helpers import (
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
        self, service: IntakeService, github_server: StandInServer
    ) -> None:
        await service.submit(a_submission())

        issues = posts_to(github_server, ISSUES_PATH)
        assert len(issues) == 2
        assert labels_of(issues[0]) == ["USER"]
        assert sorted(labels_of(issues[1])) == ["USER-REPORTED-BUG", "needs-maintainer-approval"]
        links = posts_to(github_server, SUB_ISSUES_PATH)
        assert len(links) == 1
        assert json_of(links[0]) == {"sub_issue_id": ISSUE_ID}
        assert github_server.requests.index(links[0]) > github_server.requests.index(issues[1])

    async def test_nothing_personal_is_sent_to_github(
        self, service: IntakeService, github_server: StandInServer
    ) -> None:
        await service.submit(a_submission())

        sent = text_sent(github_server)
        assert "invoices fail" in sent.lower()
        for value in PERSONAL_VALUES:
            assert value not in sent

    async def test_the_ticket_body_carries_the_submission_id_as_reference(
        self, service: IntakeService, github_server: StandInServer
    ) -> None:
        await service.submit(a_submission("sub-0042"))

        ticket = posts_to(github_server, ISSUES_PATH)[1]
        assert "sub-0042" in str(json_of(ticket)["body"])

    async def test_the_screenshot_is_never_sent_and_the_record_holds_the_masked_one(
        self, service: IntakeService, github_server: StandInServer, records: IntakeRecordRepository
    ) -> None:
        screenshot = a_screenshot()

        await service.submit(a_submission("sub-0043", screenshot=screenshot))

        assert all(screenshot.png_base64 not in request.body for request in github_server.requests)
        record = records.load("sub-0043")
        assert record is not None
        assert record.submission.screenshot is not None
        image = Image.open(BytesIO(b64decode(record.submission.screenshot.png_base64))).convert("RGB")
        assert image.getpixel((1, 1)) == (0, 0, 0)
        assert image.getpixel((6, 6)) == (255, 255, 255)

    async def test_the_receipt_is_received_with_the_submission_id_as_reference(self, service: IntakeService) -> None:
        receipt = await service.submit(a_submission("sub-0044"))

        assert receipt == IntakeReceipt(reference="sub-0044", status=RequestState.RECEIVED)

    async def test_the_record_is_saved_filed_on_the_public_route(
        self, service: IntakeService, records: IntakeRecordRepository
    ) -> None:
        await service.submit(a_submission("sub-0045"))

        record = records.load("sub-0045")
        assert record is not None
        assert record.route == IntakeRoute.PUBLIC_ISSUE
        assert record.filed is True
        assert record.sub_issue_linked is True

    async def test_the_whole_call_completes_within_five_seconds(self, service: IntakeService) -> None:
        started = monotonic()

        await service.submit(a_submission("sub-0046", screenshot=a_screenshot()))

        assert monotonic() - started < 5
