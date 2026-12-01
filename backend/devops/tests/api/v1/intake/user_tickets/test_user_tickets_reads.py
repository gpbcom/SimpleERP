from __future__ import annotations

from typing import List

import httpx
import pytest

from erp_devops.storage.request.request_repository import RequestRepository
from tests.api.v1.intake.helpers import (
    ADVISORY_ID,
    APPROVAL,
    BUG,
    DRAFT_PATH,
    FEATURE_REQUEST,
    SECURITY_TEXT,
    TICKETS_PATH,
    a_record,
    an_issue,
    answer_issue,
    is_problem,
)
from tests.support.stand_in.stand_in_server import StandInServer


class TestUserTicketsReads:
    async def test_a_ticket_is_read_with_its_feature_and_its_triage(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await repository.create(a_record("sub-0002", kind="feature", feature=7, ticket=8))
        labels = [FEATURE_REQUEST, APPROVAL, "late", "severity:critical", "priority:3", "triage:late"]
        answer_issue(stand_in, an_issue(8, labels))

        response = await client.get(f"{TICKETS_PATH}/8")

        assert response.status_code == 200
        assert response.json() == {
            "issue": 8,
            "component_label": FEATURE_REQUEST,
            "reporters": 1,
            "state": "late",
            "feature": {"issue": 7, "label": "USER", "ticket": 8, "state": "active"},
            "triage": {"severity": "critical", "priority": 3, "state": "late"},
        }

    async def test_a_ticket_without_triage_label_has_the_default_triage(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository
    ) -> None:
        await repository.create(a_record("sub-0001", feature=5, ticket=6))
        answer_issue(stand_in, an_issue(6, [BUG, APPROVAL]))

        body = (await client.get(f"{TICKETS_PATH}/6")).json()

        assert body["state"] == "open"
        assert body["triage"] == {"severity": "normal", "priority": 1, "state": "on_time"}

    @pytest.mark.parametrize("number", [99, 5])
    async def test_an_unknown_ticket_or_an_issue_that_is_no_ticket_is_a_404_problem(
        self, client: httpx.AsyncClient, stand_in: StandInServer, repository: RequestRepository, number: int
    ) -> None:
        await repository.create(a_record("sub-0001", feature=5, ticket=6))
        answer_issue(stand_in, an_issue(5, ["USER"]))

        assert is_problem(await client.get(f"{TICKETS_PATH}/{number}"), 404)

    @pytest.mark.parametrize("number", ["0", "-4", "six"])
    async def test_an_issue_number_that_is_not_a_positive_integer_is_a_422_problem(
        self, client: httpx.AsyncClient, number: str
    ) -> None:
        assert is_problem(await client.get(f"{TICKETS_PATH}/{number}"), 422)

    async def test_the_next_waiting_request_is_the_draft_of_the_ticket(
        self, client: httpx.AsyncClient, repository: RequestRepository
    ) -> None:
        await repository.create(a_record("sub-0001", filed=True))
        await repository.create(a_record("sub-0002", kind="feature", filed=False))
        await repository.create(a_record("sub-0003", filed=False))

        response = await client.get(DRAFT_PATH)

        assert response.status_code == 200
        assert response.json() == {
            "reference": "sub-0002",
            "component_label": FEATURE_REQUEST,
            "labels": [FEATURE_REQUEST, APPROVAL],
            "reporter": "Ada",
        }

    async def test_no_waiting_request_is_a_404_problem(
        self, client: httpx.AsyncClient, repository: RequestRepository
    ) -> None:
        assert is_problem(await client.get(DRAFT_PATH), 404)
        await repository.create(a_record("sub-0001", filed=True))

        assert is_problem(await client.get(DRAFT_PATH), 404)

    async def test_a_waiting_security_report_is_never_a_draft(
        self, client: httpx.AsyncClient, repository: RequestRepository
    ) -> None:
        await repository.create(a_record("sub-0001", security=True, filed=False))

        response = await client.get(DRAFT_PATH)

        assert is_problem(response, 404)
        assert SECURITY_TEXT not in response.text
        assert ADVISORY_ID not in response.text

    @pytest.mark.parametrize("path", ["draft", "8"])
    async def test_the_ticket_routes_are_read_only(self, client: httpx.AsyncClient, path: str) -> None:
        statuses: List[int] = []
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            statuses.append((await client.request(method, f"{TICKETS_PATH}/{path}")).status_code)

        assert statuses == [405, 405, 405, 405]
