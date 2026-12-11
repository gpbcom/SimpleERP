from __future__ import annotations

from typing import Awaitable, Callable, ClassVar, Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.helpers import is_problem


class TestRequestStatusComments:
    """The tests of the comments of a request, read and written by the customer.

    Attributes:
        COMMENTS (ClassVar[str]): The path of the comments of request 41.
        ACME (ClassVar[Dict[str, str]]): The headers of the owner of the company that owns the request.
        OTHER (ClassVar[Dict[str, str]]): The headers of the owner of another company.
    """

    COMMENTS: ClassVar[str] = "/v1/request-statuses/41/comments"
    ACME: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}
    OTHER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Other"}

    def test_an_unknown_request_is_answered_404(self, client: TestClient) -> None:
        """Check that the comments of a request that does not exist are answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
        """
        assert is_problem(client.get("/v1/request-statuses/999/comments", headers=self.ACME), 404)

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger", ""])
    def test_a_role_that_may_not_comment_is_refused_with_403(self, client: TestClient, role: str) -> None:
        """Check that a role that may not comment is refused with a 403, when it reads and when it writes.

        Args:
            client (TestClient): The test client of the application.
            role (str): The role of the caller.
        """
        headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "Acme"}
        assert client.get(self.COMMENTS, headers=headers).status_code == 403
        assert client.post(self.COMMENTS, json={"text": "Hello"}, headers=headers).status_code == 403

    async def test_a_request_without_comment_lists_an_empty_array(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that a request without any comment lists an empty array.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        response = client.get(self.COMMENTS, headers=self.ACME)
        assert response.status_code == 200
        assert response.json() == []

    async def test_a_comment_sent_is_answered_201_and_then_listed(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that a comment sent is answered with a 201 and is then listed.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        response = client.post(self.COMMENTS, json={"text": "Any news?"}, headers=self.ACME)
        assert response.status_code == 201
        assert (response.json()["request"], response.json()["text"]) == (41, "Any news?")
        listed = client.get(self.COMMENTS, headers=self.ACME).json()
        assert [comment["text"] for comment in listed] == ["Any news?"]

    async def test_an_administrator_may_comment_and_read(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that an administrator may comment and read the comments.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        headers = {"X-SimpleERP-Role": "administrator", "X-SimpleERP-Company": "Acme"}
        assert client.post(self.COMMENTS, json={"text": "Thanks"}, headers=headers).status_code == 201
        assert client.get(self.COMMENTS, headers=headers).status_code == 200

    async def test_a_request_of_another_company_is_answered_404(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]]
    ) -> None:
        """Check that reading or writing the comments of a request of another company is answered with a 404 problem.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
        """
        await open_request(41)
        assert is_problem(client.get(self.COMMENTS, headers=self.OTHER), 404)
        assert is_problem(client.post(self.COMMENTS, json={"text": "Hello"}, headers=self.OTHER), 404)

    @pytest.mark.parametrize("body", [{}, {"text": ""}, {"text": "   "}, {"text": 7}, {"text": "x", "extra": 1}])
    async def test_a_bad_body_is_answered_422_with_a_problem(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]], body: Dict[str, JsonValue]
    ) -> None:
        """Check that a body that is empty, blank, mistyped or has an extra key is answered with a 422 problem.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            body (Dict[str, JsonValue]): The body sent.
        """
        await open_request(41)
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
    async def test_a_bad_body_names_its_fields_and_never_what_was_sent(
        self, client: TestClient, open_request: Callable[[int], Awaitable[None]], body: Dict[str, JsonValue], field: str
    ) -> None:
        """Check that a bad body gets a 422 problem that names the faulty field and never quotes what was sent.

        Args:
            client (TestClient): The test client of the application.
            open_request (Callable[[int], Awaitable[None]]): The function that opens one request.
            body (Dict[str, JsonValue]): The body sent.
            field (str): The only field the problem is expected to name.
        """
        await open_request(41)
        response = client.post(self.COMMENTS, json=body, headers=self.ACME)
        assert is_problem(response, 422)
        assert response.json()["code"] == "DEVOPS-REQUEST-01"
        assert response.json()["fields"] == [field]
        assert "secret words" not in response.text
