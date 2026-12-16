from __future__ import annotations

from typing import Tuple

import pytest
from fastapi.testclient import TestClient

from erp_models.context.enums import RefusalReason
from tests.api.middlewares.rights.helpers import (
    COMPANY_ID,
    REQUEST_ID,
    SECRET_TOKEN,
    USER_ID,
    build_app,
    build_rights,
    load_catalog,
    request_headers,
)


class TestRefusalHandler:
    """Test the behaviour of ``RefusalHandler``."""

    def refused(self) -> Tuple[TestClient, int, str]:
        """Send an unauthorised request and return the client with the catalogue status and code.

        Returns:
            Tuple[TestClient, int, str]: The refused result.
        """
        catalog = load_catalog()
        client = TestClient(build_app(build_rights([], catalog), catalog))
        expected = catalog.code_for(RefusalReason.NO_POLICY)
        return client, expected.status, expected.code

    def test_a_refusal_answers_with_the_catalogue_status(self) -> None:
        """Check that a refusal answers with the catalogue status."""
        client, status, _ = self.refused()
        response = client.get(
            "/records/invoice/R-1", params={"action": "invoice.read", "company": COMPANY_ID}, headers=request_headers()
        )
        assert response.status_code == status

    def test_a_refusal_is_problem_json_with_its_code(self) -> None:
        """Check that a refusal is problem json with its code."""
        client, _, code = self.refused()
        response = client.get(
            "/records/invoice/R-1", params={"action": "invoice.read", "company": COMPANY_ID}, headers=request_headers()
        )
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == code

    def test_the_instance_is_the_request_id(self) -> None:
        """Check that the instance is the request id."""
        client, _, _ = self.refused()
        response = client.get(
            "/records/invoice/R-1", params={"action": "invoice.read", "company": COMPANY_ID}, headers=request_headers()
        )
        assert response.json()["instance"] == REQUEST_ID

    @pytest.mark.parametrize("secret", [SECRET_TOKEN, USER_ID, COMPANY_ID])
    def test_the_body_holds_no_header_value_of_the_request(self, secret: str) -> None:
        """Check that the body holds no header value of the request.

        Args:
            secret (str): The secret that must never appear in the answer.
        """
        client, _, _ = self.refused()
        response = client.get(
            "/records/invoice/R-1",
            params={"action": "invoice.read", "company": "company-0000"},
            headers=request_headers(),
        )
        assert secret not in response.text
