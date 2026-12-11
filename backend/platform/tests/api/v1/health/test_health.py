from __future__ import annotations

import logging

import httpx
import pytest
from fastapi import FastAPI

from erp_platform.api.dependencies import get_health_service, get_logger
from erp_platform.api.v1.health.health import router
from erp_platform.service.health.health import HealthService
from tests.api.v1.health.health_recording import RecordingHealthService


class TestHealth:
    def a_health_service(self) -> HealthService:
        return HealthService()

    def the_recorder(self) -> RecordingHealthService:
        return self.recorder

    def a_logger(self) -> logging.Logger:
        return logging.getLogger("platform.tests.health")

    def a_client(self) -> httpx.AsyncClient:
        app = FastAPI()
        app.include_router(router)
        app.dependency_overrides[get_health_service] = self.a_health_service
        app.dependency_overrides[get_logger] = self.a_logger
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")

    def test_the_route_is_tagged_health(self) -> None:
        assert router.tags == ["health"]

    async def test_health_answers_ok_as_json(self) -> None:
        async with self.a_client() as client:
            response = await client.get("/v1/health")

        assert response.status_code == 200
        assert response.headers["content-type"].startswith("application/json")
        assert response.json() == {"status": "ok"}

    async def test_the_router_carries_its_v1_prefix(self) -> None:
        async with self.a_client() as client:
            response = await client.get("/health")

        assert response.status_code == 404

    @pytest.mark.parametrize("method", ["POST", "PUT", "PATCH", "DELETE"])
    async def test_health_accepts_only_get(self, method: str) -> None:
        async with self.a_client() as client:
            response = await client.request(method, "/v1/health")

        assert response.status_code == 405

    async def test_the_first_record_of_the_endpoint_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG, logger="platform.tests.health"):
            async with self.a_client() as client:
                await client.get("/v1/health")

        records = [record for record in caplog.records if record.name == "platform.tests.health"]
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    async def test_the_router_calls_get_with_no_key(self) -> None:
        self.recorder = RecordingHealthService()
        app = FastAPI()
        app.include_router(router)
        app.dependency_overrides[get_health_service] = self.the_recorder
        app.dependency_overrides[get_logger] = self.a_logger
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
            response = await client.get("/v1/health")

        assert response.status_code == 200
        assert self.recorder.keys == [None]
