from __future__ import annotations

from typing import Awaitable, Callable, Dict

import pytest
from starlette.testclient import TestClient

from tests.api.ai.a2a.agent.helpers import ACME, MAINTAINER, ask, open_request, state_of


class TestA2aAgentRights:
    """The tests of the roles and companies the A2A agent accepts."""

    @pytest.mark.parametrize(
        "headers",
        [{}, {"X-SimpleERP-Role": "maintainer"}, {"X-SimpleERP-Role": "visitor", "X-SimpleERP-Company": "Acme"}],
    )
    async def test_a_caller_without_the_right_role_is_rejected(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]], headers: Dict[str, str]
    ) -> None:
        """Check that a caller with no headers, a missing company or an unknown role gets a rejected task.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
            headers (Dict[str, str]): The headers of the call.
        """
        await seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-status-get", {"request_id": 41}, headers=headers)
        assert state_of(task) == "rejected"

    async def test_the_request_of_another_company_is_rejected(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that asking for the status of a request of another company gets a rejected task.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
        """
        await seed("sub-0001", 41, "Other")
        open_request(backend, 41)
        task = ask(client, "request-status-get", {"request_id": 41}, headers=ACME)
        assert state_of(task) == "rejected"

    async def test_a_maintainer_offers_the_factory(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a confirmed factory offer made as a maintainer completes the task.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
        """
        await seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-factory-offer", {"request_id": 41}, confirmed=True, headers=MAINTAINER)
        assert state_of(task) == "completed"

    async def test_an_owner_cannot_offer_the_factory(
        self, client: TestClient, backend: TestClient, seed: Callable[..., Awaitable[None]]
    ) -> None:
        """Check that a confirmed factory offer made as an owner gets a rejected task.

        Args:
            client (TestClient): The test client of the application.
            backend (TestClient): The test client of the back-end application.
            seed (Callable[..., Awaitable[None]]): The seeder of a request status.
        """
        await seed("sub-0001", 41)
        open_request(backend, 41)
        task = ask(client, "request-factory-offer", {"request_id": 41}, confirmed=True, headers=ACME)
        assert state_of(task) == "rejected"
