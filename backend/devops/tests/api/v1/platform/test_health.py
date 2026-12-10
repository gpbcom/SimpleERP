from __future__ import annotations

import logging

import httpx
import pytest
from fastapi import FastAPI

from erp_devops.api.dependencies import get_health_service
from erp_devops.api.v1.platform.health import router
from erp_devops.service.platform.health import HealthService


class TestHealth:
    def a_health_service(self) -> HealthService:
        return HealthService()

    def client(self) -> httpx.AsyncClient:
        application = FastAPI()
        application.include_router(router)
        application.dependency_overrides[get_health_service] = self.a_health_service
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url="http://probe")

    def test_the_route_is_tagged_health(self) -> None:
        assert router.tags == ["health"]

    async def test_get_health_answers_a_json_ok(self) -> None:
        async with self.client() as client:
            reply = await client.get("/v1/health")
        assert reply.status_code == 200
        assert "application/json" in reply.headers["content-type"]
        assert reply.json() == {"status": "ok"}

    async def test_the_router_carries_its_v1_prefix(self) -> None:
        async with self.client() as client:
            versioned = await client.get("/v1/health")
            bare = await client.get("/health")
        assert versioned.status_code == 200
        assert bare.status_code == 404

    @pytest.mark.parametrize("verb", ["POST", "PUT", "PATCH", "DELETE"])
    async def test_health_refuses_every_verb_but_get(self, verb: str) -> None:
        async with self.client() as client:
            reply = await client.request(verb, "/v1/health")
        assert reply.status_code == 405

    async def test_get_health_logs_an_info_start_line(self, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG):
            async with self.client() as client:
                await client.get("/v1/health")

        assert any(
            record.levelno == logging.INFO and record.getMessage().startswith("Start ") for record in caplog.records
        )
