from __future__ import annotations

from typing import Callable, Dict

import pytest
from starlette.testclient import TestClient

from tests.api.a2a_agent.helpers import ACME, MAINTAINER, ask, open_request, state_of


class TestA2aAgentRights:
    @pytest.mark.parametrize(
        "headers",
        [{}, {"X-SimpleERP-Role": "maintainer"}, {"X-SimpleERP-Role": "visitor", "X-SimpleERP-Company": "Acme"}],
    )
    def test_a_caller_without_the_right_role_is_rejected(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None], headers: Dict[str, str]
    ) -> None:
        seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-status-get", {"request_id": 41}, headers=headers)
        assert state_of(task) == "rejected"

    def test_the_request_of_another_company_is_rejected(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41, "Other")
        open_request(backend, 41)
        task = ask(client, "request-status-get", {"request_id": 41}, headers=ACME)
        assert state_of(task) == "rejected"

    def test_a_maintainer_offers_the_factory(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-factory-offer", {"request_id": 41}, confirmed=True, headers=MAINTAINER)
        assert state_of(task) == "completed"

    def test_an_owner_cannot_offer_the_factory(
        self, client: TestClient, backend: TestClient, seed: Callable[..., None]
    ) -> None:
        seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-factory-offer", {"request_id": 41}, confirmed=True, headers=ACME)
        assert state_of(task) == "rejected"
