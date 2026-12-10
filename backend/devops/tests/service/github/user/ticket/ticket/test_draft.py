from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.ids.record_id import RecordId
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission
from erp_models.schema.responses.github.user.ticket.draft import TicketDraft


def a_record(submission_id: str, kind: str = "bug", filed: bool = True, security: bool = False) -> IntakeRecord:
    request = BugOrFeatureRequest(company="Acme", reporter="Ada", kind=kind, text="The total is wrong.")
    return IntakeRecord(
        submission=IntakeSubmission(submission_id=submission_id, request=request, security=security),
        route=IntakeRoute.PRIVATE_ADVISORY if security else IntakeRoute.PUBLIC_ISSUE,
        advisory_id="GHSA-abcd-efgh-ijkl" if security else None,
        filed=filed,
    )


class TestUserTicketDraft:
    @pytest.fixture
    def intake(self, tmp_path: Path) -> IntakeConfig:
        return IntakeConfig(records_dir=str(tmp_path / "records"), secrets_dir=str(tmp_path / "secrets"))

    @pytest.fixture
    def requests(self, intake: IntakeConfig) -> RequestRepository:
        return RequestRepository(Path(intake.records_dir))

    @pytest.fixture
    def service(self, intake: IntakeConfig) -> UserTicketService:
        return UserTicketService(intake, GithubAppConfig())

    async def test_the_draft_is_the_first_request_not_filed_yet(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        for record in [
            a_record("sub-0001"),
            a_record("sub-0002", kind="feature", filed=False),
            a_record("sub-0003", filed=False),
        ]:
            await requests.create(record)

        draft = await service.draft()

        assert isinstance(draft, TicketDraft)
        assert isinstance(draft.reference, RecordId)
        assert draft.model_dump(mode="json") == {
            "reference": "sub-0002",
            "component_label": "USER-FEATURE-REQUEST",
            "labels": ["USER-FEATURE-REQUEST", "needs-maintainer-approval"],
            "reporter": "Ada",
        }

    async def test_no_draft_when_no_request_is_stored(self, service: UserTicketService) -> None:
        assert await service.draft() is None

    async def test_no_draft_when_every_request_is_filed(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        await requests.create(a_record("sub-0001"))

        assert await service.draft() is None

    async def test_a_security_report_that_waits_is_never_a_draft(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        await requests.create(a_record("sub-0001", security=True, filed=False))
        await requests.create(a_record("sub-0002", filed=False))

        draft = await service.draft()

        assert draft is not None
        assert draft.reference == RecordId(value="sub-0002")
        assert str(draft.reference) == "sub-0002"
