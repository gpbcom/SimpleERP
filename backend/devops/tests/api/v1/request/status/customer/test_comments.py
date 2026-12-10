from __future__ import annotations

from typing import Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusComments:
    COMMENTS: ClassVar[str] = "/v1/request-statuses/41/comments"
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}

    def test_a_request_without_comment_lists_an_empty_array(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        response = client.get(self.COMMENTS, headers=self.ACME)
        assert response.status_code == 200
        assert response.json() == []

    def test_a_comment_sent_is_answered_201_and_then_listed(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        response = client.post(self.COMMENTS, json={"text": "Any news?"}, headers=self.ACME)
        assert response.status_code == 201
        assert (response.json()["request"], response.json()["text"]) == (41, "Any news?")
        listed = client.get(self.COMMENTS, headers=self.ACME).json()
        assert [comment["text"] for comment in listed] == ["Any news?"]

    def test_an_administrator_may_comment_and_read(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert client.post(self.COMMENTS, json={"text": "Thanks"}, headers=headers).status_code == 201
        assert client.get(self.COMMENTS, headers=headers).status_code == 200

    def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, open_request: Callable[[int], None]
    ) -> None:
        open_request(41)
        assert is_problem(client.get(self.COMMENTS, headers=self.OTHER), 404)
        assert is_problem(client.post(self.COMMENTS, json={"text": "Hello"}, headers=self.OTHER), 404)

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        assert is_problem(client.get("/v1/request-statuses/999/comments", headers=self.ACME), 404)

    @pytest.mark.parametrize("body", [{}, {"text": ""}, {"text": "   "}, {"text": 7}, {"text": "x", "extra": 1}])
    def test_a_bad_body_is_answered_422_with_a_problem(
        self, client: TestClient, open_request: Callable[[int], None], body: Dict[str, JsonValue]
    ) -> None:
        open_request(41)
        assert is_problem(client.post(self.COMMENTS, json=body, headers=self.ACME), 422)

    @pytest.mark.parametrize(
        ("body", "field"),
        [
            ({}, "text"),
            ({"text": "   "}, "text"),
            ({"text": 7}, "text"),
            ({"text": "secret words", "extra": 1}, "extra"),
        ],
    )
    def test_a_bad_body_names_its_fields_and_never_what_was_sent(
        self, client: TestClient, open_request: Callable[[int], None], body: Dict[str, JsonValue], field: str
    ) -> None:
        open_request(41)
        response = client.post(self.COMMENTS, json=body, headers=self.ACME)
        assert is_problem(response, 422)
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]
        assert "secret words" not in response.text

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_comment_is_refused_with_403(self, client: TestClient, role: str) -> None:
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(self.COMMENTS, headers=headers).status_code == 403
        assert client.post(self.COMMENTS, json={"text": "Hello"}, headers=headers).status_code == 403
