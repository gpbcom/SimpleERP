from __future__ import annotations

from typing import Dict, List

from fastapi.testclient import TestClient
from pydantic import JsonValue

from tests.api.v1.request.status.seeder import RequestStatusSeeder


class RequestOpener:
    MOMENT = "2026-12-01T10:00:00+00:00"

    def __init__(self, client: TestClient, seed: RequestStatusSeeder) -> None:
        self.client = client
        self.seed = seed

    def post(self, payload: Dict[str, JsonValue]) -> None:
        self.client.post("/v1/request-statuses/github-events", json=payload, headers={"X-SimpleERP-Role": "maintainer"})

    def open(self, request: int) -> None:
        self.seed(f"sub-{request}", request)
        self.post({"action": "opened", "request": request, "occurred_at": self.MOMENT})

    def ship(self, request: int) -> None:
        self.open(request)
        events: List[Dict[str, JsonValue]] = [
            {"action": "milestoned", "request": request, "milestone": "1.2.0", "occurred_at": self.MOMENT},
            {"action": "published", "release": "1.2.0", "occurred_at": self.MOMENT},
        ]
        for payload in events:
            self.post(payload)
