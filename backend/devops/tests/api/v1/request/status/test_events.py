from __future__ import annotations

import json
from typing import Awaitable, Callable, ClassVar, Dict, List

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pydantic import JsonValue
from sqlalchemy import text

from erp_devops.storage.bases.database import Database
from tests.api.v1.helpers import is_problem


class TestRequestStatusEvents:
    """The tests of the GitHub events that change the status of a request, and of the notices they write.

    Attributes:
        EVENTS (ClassVar[str]): The path of the GitHub events.
        NOTICES (ClassVar[str]): The path of the notices.
        MAINTAINER (ClassVar[Dict[str, str]]): The headers of a maintainer.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the request.
        VOTER (ClassVar[Dict[str, str]]): The headers of the owner of a company that votes.
        MOMENT (ClassVar[str]): The time every event occurs at.
    """

    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    NOTICES: ClassVar[str] = "/v1/request-statuses/notices"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    VOTER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Voter Co"}
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"

    def event(self, action: str, request: int, **fields: JsonValue) -> Dict[str, JsonValue]:
        """Build the body of one GitHub event.

        Args:
            action (str): The action of the event.
            request (int): The number of the request the event is about.
            **fields (JsonValue): The other fields of the event.

        Returns:
            Dict[str, JsonValue]: The body of the event.
        """
        return {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}

    def post(self, client: TestClient, payload: Dict[str, JsonValue]) -> Response:
        """Send one GitHub event as a maintainer.

        Args:
            client (TestClient): The test client of the application.
            payload (Dict[str, JsonValue]): The body of the event.

        Returns:
            Response: The response of the application.
        """
        return client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def kinds(self, client: TestClient, headers: Dict[str, str]) -> List[str]:
        """Read the kinds of the notices that the caller sees.

        Args:
            client (TestClient): The test client of the application.
            headers (Dict[str, str]): The headers of the caller.

        Returns:
            List[str]: The kind of each notice of the first page.
        """
        return [notice["kind"] for notice in client.get(self.NOTICES, headers=headers).json()["items"]]

    def test_an_event_of_an_unknown_issue_is_skipped_and_changes_nothing(self, client: TestClient) -> None:
        """Check that an event of an issue that is no request is answered 200 with no change.

        Args:
            client (TestClient): The test client of the application.
        """
        response = self.post(client, self.event("opened", 999))
        assert response.status_code == 200
        assert response.json() == []

    @pytest.mark.parametrize(
        ("field", "payload"),
        [
            ("action", {"action": "exploded", "request": 41, "occurred_at": "2026-12-01T10:00:00+00:00"}),
            ("occurred_at", {"action": "opened", "request": 41}),
            ("occurred_at", {"action": "opened", "request": 41, "occurred_at": "2026-12-01T10:00:00"}),
            ("request", {"action": "opened", "request": 0, "occurred_at": "2026-12-01T10:00:00+00:00"}),
            ("request", {"action": "opened", "request": True, "occurred_at": "2026-12-01T10:00:00+00:00"}),
            ("release", {"action": "published", "release": "next", "occurred_at": "2026-12-01T10:00:00+00:00"}),
        ],
    )
    def test_a_bad_event_is_answered_422_naming_the_field(
        self, client: TestClient, field: str, payload: Dict[str, JsonValue]
    ) -> None:
        """Check that a bad event is answered with a 422 problem that names the faulty field.

        Args:
            client (TestClient): The test client of the application.
            field (str): The field the problem is expected to name.
            payload (Dict[str, JsonValue]): The body of the event.
        """
        response = self.post(client, payload)
        assert response.status_code == 422
        assert response.headers["content-type"].startswith("application/problem+json")
        assert field in json.dumps(response.json()["fields"])

    @pytest.mark.parametrize("headers", [{}, {"X-SimpleERP-Role": "owner"}, {"X-SimpleERP-Role": "administrator"}])
    def test_an_event_from_a_role_that_may_not_record_is_refused_with_403(
        self, client: TestClient, headers: Dict[str, str]
    ) -> None:
        """Check that an event sent without the role of a maintainer is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            headers (Dict[str, str]): The headers of the caller.
        """
        response = client.post(self.EVENTS, json=self.event("opened", 41), headers=headers)
        assert response.status_code == 403

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger"])
    def test_the_notices_are_refused_with_403_to_a_role_that_may_not_read_them(
        self, client: TestClient, role: str
    ) -> None:
        """Check that a role that may not read the notices is refused with a 403.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(self.NOTICES, headers=headers).status_code == 403

    def test_the_notices_are_refused_with_403_without_a_company(self, client: TestClient) -> None:
        """Check that the notices are refused with a 403 when the caller has no company.

        Args:
            client (TestClient): The test client of the application.
        """
        assert client.get(self.NOTICES, headers={"X-SimpleERP-Role": "owner"}).status_code == 403

    @pytest.mark.parametrize("params", [{"cursor": "not-a-cursor"}, {"limit": 0}, {"limit": 51}, {"limit": "many"}])
    def test_bad_paging_is_refused_with_422(self, client: TestClient, params: Dict[str, JsonValue]) -> None:
        """Check that a cursor or a limit the notices do not accept is refused with a 422.

        Args:
            client (TestClient): The test client of the application.
            params (Dict[str, JsonValue]): The query parameters sent.
        """
        assert client.get(self.NOTICES, params=params, headers=self.ACME).status_code == 422

    async def test_an_opened_event_gives_a_received_status(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an opened event gives the status received to the request.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        response = self.post(client, self.event("opened", 41, title="The total is wrong"))
        assert response.status_code == 200
        assert [(change["request"], change["status"]) for change in response.json()] == [(41, "received")]

    async def test_a_status_change_tells_the_reporter_in_the_app_in_plain_words_with_the_ai_disclosed(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a status change writes one notice in the app, with the AI disclosed and a text.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        items = client.get(self.NOTICES, headers=self.ACME).json()["items"]
        assert len(items) == 1
        assert items[0]["request"] == 41
        assert items[0]["channel"] == "app"
        assert items[0]["kind"] == "status-changed"
        assert items[0]["status"] == "received"
        assert items[0]["ai_disclosed"] is True
        assert items[0]["text"].strip()

    async def test_a_status_change_also_stores_an_email_notice_in_the_database(
        self, client: TestClient, seed: Callable[..., Awaitable[None]], database: Database
    ) -> None:
        """Check that a status change also stores a notice by email, in the database.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
            database (Database): The open database of the test.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        async with database.connection() as connection:
            result = await connection.execute(text("select channel from devops.request_notice"))
            channels = {str(channel) for channel in result.scalars().all()}
        assert channels == {"app", "email"}

    async def test_the_notices_of_one_company_are_never_shown_to_another(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the notices of one company are not listed to another company.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        other = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}
        assert client.get(self.NOTICES, headers=other).json()["items"] == []

    async def test_a_study_label_gives_a_studied_status(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the study label gives the status studied.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        response = self.post(client, self.event("labeled", 41, label="studied"))
        assert [(change["request"], change["status"]) for change in response.json()] == [(41, "studied")]

    async def test_a_milestone_gives_a_planned_status_with_its_release(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a milestone gives the status planned, with the release of the milestone.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        change = self.post(client, self.event("milestoned", 41, milestone="1.2.0")).json()[0]
        assert (change["status"], change["release"]) == ("planned", "1.2.0")

    async def test_a_not_planned_closure_gives_a_declined_status_with_its_reason(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that closing a request as not planned gives the status declined, with the reason given.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        declined = self.event("closed", 41, state_reason="not_planned", reason="Too specific")
        change = self.post(client, declined).json()[0]
        assert (change["status"], change["reason"]) == ("declined", "Too specific")

    async def test_a_declined_closure_without_a_reason_is_refused_with_a_problem(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that closing a request as not planned without a reason is refused with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        response = self.post(client, self.event("closed", 41, state_reason="not_planned"))
        assert is_problem(response, 422)

    async def test_a_published_release_ships_the_planned_request_and_tells_its_owner_and_its_voters(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a published release ships the request and notifies its owner and its voter.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        self.post(client, self.event("closed", 41, state_reason="not_planned", reason="Too specific"))
        assert client.post("/v1/request-votes", json={"request_id": 41}, headers=self.VOTER).status_code == 201
        self.post(client, self.event("labeled", 41, label="studied"))
        self.post(client, self.event("milestoned", 41, milestone="1.2.0"))
        response = self.post(client, {"action": "published", "release": "v1.2.0", "occurred_at": self.MOMENT})
        assert [(change["request"], change["status"], change["release"]) for change in response.json()] == [
            (41, "shipped", "1.2.0")
        ]
        assert "shipped" in self.kinds(client, self.ACME)
        assert "shipped" in self.kinds(client, self.VOTER)
        assert "studied-again" in self.kinds(client, self.VOTER)

    async def test_a_refused_jump_is_skipped_and_changes_nothing(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an event the status does not allow is answered 200 and changes nothing.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        self.post(client, self.event("milestoned", 41, milestone="1.2.0"))
        self.post(client, {"action": "published", "release": "1.2.0", "occurred_at": self.MOMENT})
        response = self.post(client, self.event("labeled", 41, label="studied"))
        assert response.status_code == 200
        assert response.json() == []

    async def test_a_replayed_event_writes_no_second_notice(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the same event sent twice is answered 200 and writes one notice only.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        assert self.post(client, self.event("opened", 41)).status_code == 200
        assert len(client.get(self.NOTICES, headers=self.ACME).json()["items"]) == 1

    async def test_a_change_stores_one_webhook_per_reporting_company(
        self, client: TestClient, seed: Callable[..., Awaitable[None]], database: Database
    ) -> None:
        """Check that a status change stores one webhook for the reporting company, in the database.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
            database (Database): The open database of the test.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        async with database.connection() as connection:
            result = await connection.execute(
                text("select event, ticket_number, company_id, status from devops.request_webhook")
            )
            webhooks = [tuple(row) for row in result.all()]
        assert webhooks == [("request-status-changed", 41, "Acme", "received")]

    async def test_an_administrator_reads_the_notices_of_its_company(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that an administrator reads the notices of its company.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        await seed("sub-0001", 41)
        self.post(client, self.event("opened", 41))
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert len(client.get(self.NOTICES, headers=headers).json()["items"]) == 1

    async def test_the_notices_are_paged_with_a_cursor(
        self, client: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that the notices are paged with a cursor, two then one, and the last page has no cursor.

        Args:
            client (TestClient): The test client of the application.
            seed (Callable[..., Awaitable[None]]): The seeder that files a submission as a ticket.
        """
        for request in (41, 42, 43):
            await seed(f"sub-{request}", request)
            self.post(client, self.event("opened", request))
        first = client.get(self.NOTICES, params={"limit": 2}, headers=self.ACME).json()
        cursor = first["next_cursor"]
        second = client.get(self.NOTICES, params={"limit": 2, "cursor": cursor}, headers=self.ACME).json()
        assert len(first["items"]) == 2
        assert len(second["items"]) == 1
        assert second["next_cursor"] is None
