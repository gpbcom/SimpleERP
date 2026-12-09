from __future__ import annotations

from typing import Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusFactoryOfferChoice:
    OFFER: ClassVar[str] = "/v1/request-statuses/41/factory-offer"
    CHOICE: ClassVar[str] = "/v1/request-statuses/41/factory-offer/choice"
    PUBLIC: ClassVar[str] = "/v1/request-votes/public"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}

    def offer(self, client: TestClient, open_request: Callable[[int], None]) -> None:
        open_request(41)
        client.post(self.OFFER, headers=self.MAINTAINER)

    def test_the_offer_reads_with_no_choice_and_no_price(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        self.offer(client, open_request)
        response = client.get(self.OFFER, headers=self.ACME)
        assert response.status_code == 200
        body = response.json()
        assert (body["request"], body["choice"], body["chosen_at"]) == (41, None, None)
        assert "price" not in body

    def test_an_administrator_reads_the_offer(self, client: TestClient, open_request: Callable[[int], None]) -> None:
        self.offer(client, open_request)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert client.get(self.OFFER, headers=headers).status_code == 200

    @pytest.mark.parametrize("choice", ["accepted", "declined"])
    def test_a_choice_is_recorded_and_read_back(
        self, client: TestClient, open_request: Callable[[int], None], choice: str
    ) -> None:
        self.offer(client, open_request)
        response = client.post(self.CHOICE, json={"choice": choice}, headers=self.ACME)
        assert response.status_code == 201
        assert response.json()["choice"] == choice
        assert client.get(self.OFFER, headers=self.ACME).json()["choice"] == choice

    @pytest.mark.parametrize("choice", ["accepted", "declined"])
    def test_the_request_stays_in_the_public_votes_whatever_the_choice(
        self, client: TestClient, open_request: Callable[[int], None], choice: str
    ) -> None:
        self.offer(client, open_request)
        client.post(self.CHOICE, json={"choice": choice}, headers=self.ACME)
        items = client.get(self.PUBLIC, headers=self.OTHER).json()["items"]
        assert [item["request"] for item in items] == [41]

    def test_a_second_choice_is_answered_409(self, client: TestClient, open_request: Callable[[int], None]) -> None:
        self.offer(client, open_request)
        client.post(self.CHOICE, json={"choice": "declined"}, headers=self.ACME)
        assert is_problem(client.post(self.CHOICE, json={"choice": "accepted"}, headers=self.ACME), 409)

    def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        self.offer(client, open_request)
        assert is_problem(client.get(self.OFFER, headers=self.OTHER), 404)
        assert is_problem(client.post(self.CHOICE, json={"choice": "accepted"}, headers=self.OTHER), 404)

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        assert is_problem(client.get("/v1/request-statuses/999/factory-offer", headers=self.ACME), 404)
        path = "/v1/request-statuses/999/factory-offer/choice"
        assert is_problem(client.post(path, json={"choice": "accepted"}, headers=self.ACME), 404)

    @pytest.mark.parametrize("body", [{}, {"choice": "maybe"}, {"choice": 1}, {"choice": "accepted", "extra": 1}])
    def test_a_bad_body_is_answered_422_with_a_problem(
        self, client: TestClient, open_request: Callable[[int], None], body: Dict[str, JsonValue]
    ) -> None:
        self.offer(client, open_request)
        assert is_problem(client.post(self.CHOICE, json=body, headers=self.ACME), 422)

    @pytest.mark.parametrize("role", ["administrator", "maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_choose_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.post(self.CHOICE, json={"choice": "accepted"}, headers=headers).status_code == 403

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_read_the_offer_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(self.OFFER, headers=headers).status_code == 403
