from __future__ import annotations

from typing import Type

import pytest

from erp_devops.service.exceptions import SEReadSourceNotAnsweringError, SEReadSourceRefusedError
from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.request.request import RequestRepository
from erp_models.records.request.enums import RequestKind
from tests.service.github.user.ticket.ticket.helpers import (
    APPROVAL,
    BUG,
    FEATURE_REQUEST,
    OWNER,
    REPOSITORY,
    a_record,
    an_issue,
    answer_issue,
    answer_status,
    save_records,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketServiceReads:
    """The tests of the read of one user ticket, from the stand-in of GitHub and the stored requests."""

    async def seed(self, requests: RequestRepository) -> None:
        """Store four requests, the last of which is a security report.

        Args:
            requests (RequestRepository): The repository the requests are stored in.
        """
        await save_records(
            requests,
            [
                a_record("sub-0001", feature=5, ticket=6),
                a_record("sub-0002", kind=RequestKind.FEATURE, feature=7, ticket=8),
                a_record("sub-0003", feature=9, ticket=6),
                a_record("sub-0004", feature=20, ticket=21, security=True),
            ],
        )

    async def test_a_ticket_is_read_with_its_feature_and_its_triage(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that a ticket is read with its reporters, its feature and the triage given by its labels.

        Args:
            service (UserTicketService): The service under test.
            server (StandInServer): The stand-in that answers the read.
            requests (RequestRepository): The repository of the requests.
        """
        await self.seed(requests)
        labels = [FEATURE_REQUEST, APPROVAL, "late", "severity:critical", "priority:3", "triage:late"]
        answer_issue(server, an_issue(8, labels))

        detail = await service.get(8)

        assert detail is not None
        assert detail.model_dump(mode="json") == {
            "issue": 8,
            "component_label": FEATURE_REQUEST,
            "reporters": 1,
            "state": "late",
            "feature": {"issue": 7, "label": "USER", "ticket": 8, "state": "active"},
            "triage": {"severity": "critical", "priority": 3, "state": "late"},
        }

    async def test_a_ticket_with_no_triage_label_has_the_default_triage_and_its_first_feature(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository
    ) -> None:
        """Check that a ticket with no triage label has the default triage, and its feature is the first one stored.

        Args:
            service (UserTicketService): The service under test.
            server (StandInServer): The stand-in that answers the read.
            requests (RequestRepository): The repository of the requests.
        """
        await self.seed(requests)
        answer_issue(server, an_issue(6, [BUG, APPROVAL]))

        detail = await service.get(6)

        assert detail is not None
        dumped = detail.model_dump(mode="json")
        assert dumped["triage"] == {"severity": "normal", "priority": 1, "state": "on-time"}
        assert dumped["feature"]["issue"] == 5
        assert dumped["reporters"] == 2

    @pytest.mark.parametrize("number", [7, 99, 10, 21])
    async def test_an_issue_that_is_no_ticket_with_a_public_feature_is_none(
        self, service: UserTicketService, server: StandInServer, requests: RequestRepository, number: int
    ) -> None:
        """Check that a feature issue, an unknown issue, a ticket no request names and a security ticket read as none.

        Args:
            service (UserTicketService): The service under test.
            server (StandInServer): The stand-in that answers the read.
            requests (RequestRepository): The repository of the requests.
            number (int): The number of the issue that is read.
        """
        await self.seed(requests)
        answer_issue(server, an_issue(7, ["USER"]))
        answer_issue(server, an_issue(99, ["USER"]))
        answer_issue(server, an_issue(10, [BUG, "flagged"]))
        answer_issue(server, an_issue(21, [BUG, APPROVAL]))

        assert await service.get(number) is None

    async def test_an_issue_github_does_not_know_is_none(
        self, service: UserTicketService, requests: RequestRepository
    ) -> None:
        """Check that an issue that GitHub does not know reads as none.

        Args:
            service (UserTicketService): The service under test.
            requests (RequestRepository): The repository of the requests.
        """
        await self.seed(requests)

        assert await service.get(404) is None

    @pytest.mark.parametrize(
        ("status", "error"),
        [(503, SEReadSourceNotAnsweringError), (429, SEReadSourceNotAnsweringError), (403, SEReadSourceRefusedError)],
    )
    async def test_a_github_failure_on_a_read_is_told_apart_as_not_answering_or_refused(
        self,
        service: UserTicketService,
        server: StandInServer,
        requests: RequestRepository,
        status: int,
        error: Type[Exception],
    ) -> None:
        """Check that GitHub answering 503 or 429 on a read is a source not answering, and 403 a source that refused.

        Args:
            service (UserTicketService): The service under test.
            server (StandInServer): The stand-in that answers the read.
            requests (RequestRepository): The repository of the requests.
            status (int): The HTTP status the stand-in answers.
            error (Type[Exception]): The error the service must raise, and no subclass of it.
        """
        await self.seed(requests)
        answer_status(server, f"/repos/{OWNER}/{REPOSITORY}/issues/6", status)

        with pytest.raises(error) as raised:
            await service.get(6)

        assert type(raised.value) is error
