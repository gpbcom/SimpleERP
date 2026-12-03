from __future__ import annotations

from erp_devops.service.ticket_draft.ticket_draft import TicketDraftService
from erp_devops.storage.request.request import RequestRepository
from tests.service.user_ticket.user_ticket.helpers import a_record, save_records


class TestTicketDraftService:
    async def test_the_draft_is_the_first_request_not_filed_yet(
        self, service: TicketDraftService, requests: RequestRepository
    ) -> None:
        await save_records(
            requests,
            [
                a_record("sub-0001", filed=True),
                a_record("sub-0002", kind="feature", filed=False),
                a_record("sub-0003", filed=False),
            ],
        )

        draft = await service.get(None)

        assert draft is not None
        assert draft.model_dump(mode="json") == {
            "reference": "sub-0002",
            "component_label": "USER-FEATURE-REQUEST",
            "labels": ["USER-FEATURE-REQUEST", "needs-maintainer-approval"],
            "reporter": "Ada",
        }

    async def test_no_draft_when_no_request_is_stored(self, service: TicketDraftService) -> None:
        assert await service.get(None) is None

    async def test_no_draft_when_every_request_is_filed(
        self, service: TicketDraftService, requests: RequestRepository
    ) -> None:
        await save_records(requests, [a_record("sub-0001", filed=True), a_record("sub-0002", filed=True)])

        assert await service.get(None) is None

    async def test_a_security_report_that_waits_is_never_a_draft(
        self, service: TicketDraftService, requests: RequestRepository
    ) -> None:
        await save_records(
            requests, [a_record("sub-0001", filed=True), a_record("sub-0002", security=True, filed=False)]
        )

        assert await service.get(None) is None

    async def test_a_public_request_after_a_waiting_security_report_is_the_draft(
        self, service: TicketDraftService, requests: RequestRepository
    ) -> None:
        await save_records(
            requests, [a_record("sub-0001", security=True, filed=False), a_record("sub-0002", filed=False)]
        )

        draft = await service.get(None)

        assert draft is not None
        assert draft.reference == "sub-0002"
