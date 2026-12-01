from __future__ import annotations

from erp_devops.models.requests.enums import RequestKind, RequestState
from erp_devops.service.request.request_service import RequestService
from tests.service.request.request_service.helpers import (
    EMAIL,
    ISSUES_PATH,
    PERSONAL_VALUES,
    REPORTER,
    SUB_ISSUES_PATH,
    a_submission,
    json_of,
    labels_of,
    posts_to,
    text_sent,
)
from tests.support.stand_in.stand_in_server import StandInServer

EXAMPLES = [f"When {REPORTER} exports the list, {EMAIL} sees the supplier columns", "Print the delivery slip by site"]


class TestFeatureRequests:
    async def test_a_feature_files_one_feature_then_one_ticket_then_the_link(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(kind=RequestKind.FEATURE, text="Let me export the supplier list."))

        issues = posts_to(github_server, ISSUES_PATH)
        assert len(issues) == 2
        assert labels_of(issues[0]) == ["USER"]
        assert sorted(labels_of(issues[1])) == ["USER-FEATURE-REQUEST", "needs-maintainer-approval"]
        assert len(posts_to(github_server, SUB_ISSUES_PATH)) == 1

    async def test_the_sanitised_examples_appear_in_the_ticket_body(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(kind=RequestKind.FEATURE, examples=EXAMPLES))

        body = str(json_of(posts_to(github_server, ISSUES_PATH)[1])["body"])
        assert "exports the list" in body
        assert "Print the delivery slip by site" in body

    async def test_nothing_personal_is_sent_to_github(
        self, service: RequestService, github_server: StandInServer
    ) -> None:
        await service.create(a_submission(kind=RequestKind.FEATURE, examples=EXAMPLES))

        sent = text_sent(github_server)
        for value in PERSONAL_VALUES:
            assert value not in sent

    async def test_the_request_returned_is_a_received_feature_with_the_submission_id_as_reference(
        self, service: RequestService
    ) -> None:
        item = await service.create(a_submission("sub-0050", kind=RequestKind.FEATURE))

        assert item.reference == "sub-0050"
        assert item.status == RequestState.RECEIVED
        assert item.kind == RequestKind.FEATURE
