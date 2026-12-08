from __future__ import annotations

from typing import Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.helpers import is_problem


class TestRequestStatusFactoryOffer:
    EVENTS: ClassVar[str] = "/v1/request-statuses/github-events"
    NOTICES: ClassVar[str] = "/v1/request-statuses/notices"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}

    def open_request(self, client: TestClient, request: int) -> None:
        payload = {"action": "opened", "request": request, "occurred_at": "2026-12-01T10:00:00+00:00"}
        client.post(self.EVENTS, json=payload, headers=self.MAINTAINER)

    def test_a_request_of_one_company_is_offered_the_factory_in_the_app_and_by_email(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        self.open_request(client, 41)
        response = client.post("/v1/request-statuses/41/factory-offer", headers=self.MAINTAINER)
        assert response.status_code == 201
        notices = response.json()
        assert {notice["channel"] for notice in notices} == {"app", "email"}
        assert {notice["kind"] for notice in notices} == {"factory-offer"}
        assert all(notice["ai_disclosed"] is True for notice in notices)
        assert all(notice["factory_link"] is None for notice in notices)

    def test_the_offer_is_among_the_notices_of_the_owner(self, client: TestClient, seed: Callable[..., None]) -> None:
        seed("sub-0001", 41)
        self.open_request(client, 41)
        client.post("/v1/request-statuses/41/factory-offer", headers=self.MAINTAINER)
        items = client.get(self.NOTICES, headers=self.ACME).json()["items"]
        assert "factory-offer" in [item["kind"] for item in items]

    def test_a_request_of_two_companies_is_refused_with_409(
        self, client: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        seed("sub-0002", 41, "Other")
        self.open_request(client, 41)
        response = client.post("/v1/request-statuses/41/factory-offer", headers=self.MAINTAINER)
        assert is_problem(response, 409)

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        response = client.post("/v1/request-statuses/999/factory-offer", headers=self.MAINTAINER)
        assert is_problem(response, 404)

    def test_a_bad_request_number_is_answered_422(self, client: TestClient) -> None:
        response = client.post("/v1/request-statuses/0/factory-offer", headers=self.MAINTAINER)
        assert response.status_code == 422

    @pytest.mark.parametrize("role", ["owner", "administrator", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_offer_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.post("/v1/request-statuses/41/factory-offer", headers=headers).status_code == 403
