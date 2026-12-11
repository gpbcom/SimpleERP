from __future__ import annotations

from inspect import isawaitable
from typing import ClassVar, Dict, Iterator, List, Tuple

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from starlette.requests import Request

from erp_devops.api.app import AppFactory
from erp_devops.api.dependencies import refuse_nul_text
from erp_models.base.exceptions import SETextGuardNulCharacter
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.agent.devops_agent.helpers import a_run


class TestTextGuard:
    """The tests of the guard that refuses text holding a NUL character, and of the size limit of the company header.

    Attributes:
        CANARY (str): The text that must never appear in an error answer.
        NUL_TEXT (str): The canary followed by a NUL character and a tail.
        COMPANY_HEADER (str): The name of the company header.
        OWNER (Dict[str, str]): The headers of an owner of the company ``Acme``.
    """

    CANARY: ClassVar[str] = "canary-8c1f"
    NUL_TEXT: ClassVar[str] = "canary-8c1f\x00tail"
    COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company"
    OWNER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "owner", "X-SimpleERP-Company": "Acme"}

    @pytest.fixture
    def client(self, devops_config: DevOpsConfig) -> Iterator[TestClient]:
        """Serve the application of the test through a test client.

        Args:
            devops_config (DevOpsConfig): The configuration of the test.

        Yields:
            TestClient: The client of the running application.
        """
        with TestClient(AppFactory(devops_config).build()) as test_client:
            yield test_client

    def test_a_nul_character_in_a_body_answers_422_without_quoting_the_text(self, client: TestClient) -> None:
        """Check that a NUL character in a body field answers 422 and the answer never quotes the text.

        Args:
            client (TestClient): The client of the running application.
        """
        response = client.post("/v1/agent-runs", json={**a_run(), "run_id": self.NUL_TEXT})
        assert response.status_code == 422
        assert self.CANARY not in response.text

    def test_a_nul_character_in_a_query_answers_422_without_quoting_the_text(self, client: TestClient) -> None:
        """Check that a NUL character in a query parameter answers 422 and the answer never quotes the text.

        Args:
            client (TestClient): The client of the running application.
        """
        response = client.get("/v1/agent-rights", params={"repository": self.NUL_TEXT})
        assert response.status_code == 422
        assert self.CANARY not in response.text

    def test_a_nul_character_in_a_path_answers_422_without_quoting_the_text(self, client: TestClient) -> None:
        """Check that a NUL character in a path answers 422 and the answer never quotes the text.

        Args:
            client (TestClient): The client of the running application.
        """
        response = client.get("/v1/agent-runs/canary-8c1f%00tail")
        assert response.status_code == 422
        assert self.CANARY not in response.text

    def test_a_nul_character_in_the_company_header_answers_422_without_quoting_the_text(
        self, client: TestClient
    ) -> None:
        """Check that a NUL character in the company header answers 422 and the answer never quotes the text.

        Args:
            client (TestClient): The client of the running application.
        """
        headers = {**self.OWNER, self.COMPANY_HEADER: self.NUL_TEXT}
        response = client.get("/v1/request-statuses/notices", headers=headers)
        assert response.status_code == 422
        assert self.CANARY not in response.text

    def test_a_company_id_of_129_characters_answers_422_without_quoting_it(self, client: TestClient) -> None:
        """Check that a company id of 129 characters answers 422 and the answer never quotes it.

        Args:
            client (TestClient): The client of the running application.
        """
        headers = {**self.OWNER, self.COMPANY_HEADER: "C" * 129}
        response = client.get("/v1/request-statuses/notices", headers=headers)
        assert response.status_code == 422
        assert "C" * 129 not in response.text

    def test_a_company_id_of_128_characters_is_accepted(self, client: TestClient) -> None:
        """Check that a company id of exactly 128 characters is accepted by the notices endpoint.

        Args:
            client (TestClient): The client of the running application.
        """
        headers = {**self.OWNER, self.COMPANY_HEADER: "C" * 128}
        assert client.get("/v1/request-statuses/notices", headers=headers).status_code == 200

    def test_a_refresh_run_id_of_129_characters_answers_422_without_quoting_it(self, client: TestClient) -> None:
        """Check that a copy run id of 129 characters answers 422 and the answer never quotes it.

        Args:
            client (TestClient): The client of the running application.
        """
        response = client.post("/v1/copies", json={"run_id": "r" * 129, "company_id": "C-laptop-seeded"})
        assert response.status_code == 422
        assert "r" * 129 not in response.text

    async def refuse(self, path: str, query: bytes, headers: List[Tuple[bytes, bytes]]) -> None:
        """Run the text guard on a request built from the given path, query and headers.

        Args:
            path (str): The path of the request.
            query (bytes): The raw query string of the request.
            headers (List[Tuple[bytes, bytes]]): The raw headers of the request.
        """
        scope = {
            "type": "http",
            "app": FastAPI(),
            "path": path,
            "query_string": query,
            "headers": headers,
        }
        outcome = refuse_nul_text(Request(scope))
        if isawaitable(outcome):
            await outcome

    async def test_a_request_without_a_nul_character_passes(self) -> None:
        """Check that a request with a clean path, query and company header is not refused."""
        await self.refuse("/v1/health", b"page=1", [(b"x-simpleerp-company", b"Acme")])

    async def test_a_nul_character_in_the_path_is_refused(self) -> None:
        """Check that the guard raises ``SETextGuardNulCharacter`` for a NUL character in the path."""
        with pytest.raises(SETextGuardNulCharacter):
            await self.refuse("/v1/agent-runs/run\x00id", b"", [])

    async def test_a_nul_character_in_the_query_is_refused(self) -> None:
        """Check that the guard raises ``SETextGuardNulCharacter`` for a NUL character in the query."""
        with pytest.raises(SETextGuardNulCharacter):
            await self.refuse("/v1/agent-rights", b"repository=a%00b", [])

    async def test_a_nul_character_in_the_company_header_is_refused(self) -> None:
        """Check that the guard raises ``SETextGuardNulCharacter`` for a NUL character in the company header."""
        with pytest.raises(SETextGuardNulCharacter):
            await self.refuse("/v1/health", b"", [(b"x-simpleerp-company", b"Ac\x00me")])
