from __future__ import annotations

import httpx
import pytest
from fastapi import FastAPI

from erp_devops.api.http.health_router import HealthRouter
from erp_devops.service.health.health_service import HealthService


class TestHealthRouter:
    def client_for(self, prefix: str) -> httpx.AsyncClient:
        application = FastAPI()
        application.include_router(HealthRouter(HealthService()).router, prefix=prefix)
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url="http://probe")

    async def test_get_health_answers_a_json_ok(self) -> None:
        async with self.client_for("") as client:
            reply = await client.get("/health")
        assert reply.status_code == 200
        assert "application/json" in reply.headers["content-type"]
        assert reply.json() == {"status": "ok"}

    async def test_the_router_follows_the_prefix_it_is_mounted_under(self) -> None:
        async with self.client_for("/v9") as client:
            mounted = await client.get("/v9/health")
            bare = await client.get("/health")
        assert mounted.status_code == 200
        assert bare.status_code == 404

    @pytest.mark.parametrize("verb", ["POST", "PUT", "PATCH", "DELETE"])
    async def test_health_refuses_every_verb_but_get(self, verb: str) -> None:
        async with self.client_for("") as client:
            reply = await client.request(verb, "/health")
        assert reply.status_code == 405
