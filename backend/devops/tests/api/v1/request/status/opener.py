from __future__ import annotations

from typing import Dict, List

from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.request.status.seeder import RequestStatusSeeder


class RequestOpener:
    """Open and ship requests through the GitHub events endpoint of a test client.

    Attributes:
        MOMENT (str): The time every event occurs at.
        client (TestClient): The test client of the application.
        seed (RequestStatusSeeder): The seeder of the submissions.
    """

    MOMENT = "2026-12-01T10:00:00+00:00"

    def __init__(self, client: TestClient, seed: RequestStatusSeeder) -> None:
        """Create the opener with the client and the seeder.

        Args:
            client (TestClient): The test client of the application.
            seed (RequestStatusSeeder): The seeder of the submissions.
        """
        self.client = client
        self.seed = seed

    def post(self, payload: Dict[str, JsonValue]) -> None:
        """Send one GitHub event to the application as a maintainer.

        Args:
            payload (Dict[str, JsonValue]): The body of the event.
        """
        self.client.post("/v1/request-statuses/github-events", json=payload, headers={"X-SimpleERP-Role": "maintainer"})

    async def open(self, request: int) -> None:
        """Seed one submission and open its request.

        Args:
            request (int): The number of the request.
        """
        await self.seed(f"sub-{request}", request)
        self.post({"action": "opened", "request": request, "occurred_at": self.MOMENT})

    async def ship(self, request: int) -> None:
        """Open one request, then ship it with a milestone and the publication of its release.

        Args:
            request (int): The number of the request.
        """
        await self.open(request)
        events: List[Dict[str, JsonValue]] = [
            {"action": "milestoned", "request": request, "milestone": "1.2.0", "occurred_at": self.MOMENT},
            {"action": "published", "release": "1.2.0", "occurred_at": self.MOMENT},
        ]
        for payload in events:
            self.post(payload)
