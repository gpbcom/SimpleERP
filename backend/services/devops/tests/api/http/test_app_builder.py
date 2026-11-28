from __future__ import annotations

import httpx
from fastapi import FastAPI

from erp_devops.api.http.app_builder import AppBuilder
from erp_devops.models.config.devops_config import DevopsConfig


class TestAppBuilder:
    def built(self) -> FastAPI:
        return AppBuilder(DevopsConfig()).build()

    def test_build_returns_a_fastapi_application(self) -> None:
        assert isinstance(self.built(), FastAPI)

    def test_every_call_builds_a_new_application(self) -> None:
        assert self.built() is not self.built()

    async def test_the_health_route_lives_under_v1(self) -> None:
        transport = httpx.ASGITransport(app=self.built())
        async with httpx.AsyncClient(transport=transport, base_url="http://probe") as client:
            versioned = await client.get("/v1/health")
            unversioned = await client.get("/health")
        assert versioned.status_code == 200
        assert versioned.json() == {"status": "ok"}
        assert unversioned.status_code == 404

    async def test_the_lifespan_runs_when_the_application_starts_and_stops(self) -> None:
        application = self.built()
        async with application.router.lifespan_context(application):
            transport = httpx.ASGITransport(app=application)
            async with httpx.AsyncClient(transport=transport, base_url="http://probe") as client:
                reply = await client.get("/v1/health")
        assert reply.status_code == 200
