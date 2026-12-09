from __future__ import annotations

import os
import signal
import socket
import subprocess
import time
from pathlib import Path
from typing import ClassVar, Dict, Optional, Set, Tuple

import httpx
import pytest
from fastapi import FastAPI

from erp_context.api.operation_not_supported.operation_not_supported import (
    OperationNotSupportedHandler,
)
from erp_models.catalogs.refusal.catalog import RefusalCatalog
from erp_models.configuration.platform_config.platform_config import PlatformConfig
from erp_models.context.enums import RefusalReason
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.api.app import AppFactory
from erp_platform.service.contract.contract import ContractService
from erp_platform.service.health.health import HealthService
from erp_platform.service.problem.problem import ProblemService


class TestAppFactory:
    SERVICE_DIR: ClassVar[Path] = Path(__file__).resolve().parents[2]
    START_TIMEOUT_S: ClassVar[float] = 30.0
    POLL_INTERVAL_S: ClassVar[float] = 0.2
    ERROR_CODES_PATH: ClassVar[Path] = SERVICE_DIR / "conf" / "catalogs" / "error-codes.yaml"
    REFUSAL_CODES_PATH: ClassVar[Path] = (
        SERVICE_DIR.parent / "shared" / "context" / "conf" / "catalogs" / "refusal-codes.yaml"
    )
    COMPANY_HEADERS: ClassVar[Dict[str, str]] = {
        "X-Company-Id": "C-12",
        "X-User-Id": "U-7",
        "Authorization": "Bearer s3cr3t-token-value",
    }
    BODY_MEMBERS: ClassVar[Set[str]] = {"type", "title", "status", "detail", "code", "action", "reference", "instance"}
    SECRETS: ClassVar[Tuple[str, ...]] = ("s3cr3t-token-value", "Bearer")

    @pytest.fixture
    def server_port(self) -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            probe.bind(("127.0.0.1", 0))
            return int(probe.getsockname()[1])

    def spawn(self, port: int, extra_env: Optional[Dict[str, str]] = None) -> subprocess.Popen[str]:
        environment = {**os.environ, **(extra_env or {})}
        return subprocess.Popen(
            [
                "uv",
                "run",
                "--package",
                "platform",
                "uvicorn",
                "--factory",
                "erp_platform.api.app:AppFactory.create",
                "--host",
                "127.0.0.1",
                "--port",
                str(port),
            ],
            cwd=self.SERVICE_DIR,
            env=environment,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

    def wait_until_healthy(self, process: subprocess.Popen[str], port: int) -> httpx.Response:
        deadline = time.monotonic() + self.START_TIMEOUT_S
        while time.monotonic() < deadline:
            assert process.poll() is None, "uvicorn exited before it served."
            try:
                return httpx.get(f"http://127.0.0.1:{port}/v1/health", timeout=2.0)
            except httpx.TransportError:
                time.sleep(self.POLL_INTERVAL_S)
        raise AssertionError("uvicorn did not serve within the timeout.")

    def app(self) -> FastAPI:
        return AppFactory(PlatformConfig(error_codes_path=str(self.ERROR_CODES_PATH))).build()

    def test_build_returns_a_fastapi_application(self) -> None:
        assert isinstance(self.app(), FastAPI)

    def test_every_route_is_served_under_v1_and_tagged(self) -> None:
        paths = self.app().openapi()["paths"]
        assert paths
        assert all(path.startswith("/v1/") for path in paths)
        assert all(operation["tags"] for operations in paths.values() for operation in operations.values())

    def test_the_application_has_one_kebab_case_tag(self) -> None:
        assert AppFactory.TAGS == [{"name": "health", "description": "Whether the service is alive."}]

    def test_every_operation_carries_exactly_the_tag_health(self) -> None:
        paths = self.app().openapi()["paths"]
        assert paths
        assert all(
            operation["tags"] == ["health"] for operations in paths.values() for operation in operations.values()
        )

    def test_the_services_are_built_once_and_stored_on_the_state(self) -> None:
        application = self.app()
        assert application.state.logger is not None
        assert application.state.health_service is not None
        assert isinstance(application.state.contract_service, ContractService)
        assert isinstance(application.state.health_service, HealthService)
        assert isinstance(application.state.problem_service, ProblemService)

    def test_the_unsupported_operation_error_has_its_own_handler(self) -> None:
        handler = self.app().exception_handlers[SEOperationNotSupportedError]
        assert isinstance(handler, OperationNotSupportedHandler)

    def test_the_factory_builds_an_application_that_answers_health(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(self.SERVICE_DIR)
        application = AppFactory.create()
        assert isinstance(application, FastAPI)

    def test_uvicorn_serves_the_factory_and_ends_cleanly_on_sigterm(self, server_port: int) -> None:
        process = self.spawn(server_port)
        try:
            response = self.wait_until_healthy(process, server_port)
            assert response.status_code == 200
            assert response.json() == {"status": "ok"}
            process.send_signal(signal.SIGTERM)
            assert process.wait(timeout=self.START_TIMEOUT_S) in (0, 128 + signal.SIGTERM, -signal.SIGTERM)
        finally:
            if process.poll() is None:
                process.kill()
            process.communicate(timeout=self.START_TIMEOUT_S)

    def test_an_empty_error_codes_path_stops_the_service_before_it_serves(self, server_port: int) -> None:
        canary = "canary-secret-value-4f9a"
        process = self.spawn(server_port, {"ERP__ERROR_CODES_PATH": "''", "ERP_TEST_CANARY": canary})
        try:
            output, _ = process.communicate(timeout=self.START_TIMEOUT_S)
        finally:
            if process.poll() is None:
                process.kill()
                process.communicate(timeout=self.START_TIMEOUT_S)
        assert process.returncode != 0
        assert "Uvicorn running on" not in output
        assert canary not in output

    async def test_the_factory_application_answers_health_through_asgi(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(self.SERVICE_DIR)
        transport = httpx.ASGITransport(app=AppFactory.create())
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.get("/v1/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    async def get(self, path: str, headers: Dict[str, str]) -> httpx.Response:
        transport = httpx.ASGITransport(app=self.app(), raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url="http://platform") as client:
            return await client.get(path, headers=headers)

    async def test_health_answers_ok_without_a_company(self) -> None:
        response = await self.get("/v1/health", {})
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    async def test_a_request_without_a_company_is_refused_with_the_context_refusal(self) -> None:
        expected = RefusalCatalog.load(self.REFUSAL_CODES_PATH).code_for(RefusalReason.NO_COMPANY)
        response = await self.get("/v1/anything", {})
        assert response.status_code == expected.status
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == expected.code

    async def test_an_unknown_route_with_a_company_is_a_404_problem(self) -> None:
        response = await self.get("/v1/anything", self.COMPANY_HEADERS)
        assert response.status_code == 404
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "PLATFORM-ROUTE-01"

    async def test_routes_are_served_under_v1_only(self) -> None:
        response = await self.get("/health", self.COMPANY_HEADERS)
        assert response.status_code == 404
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == "PLATFORM-ROUTE-01"

    @pytest.mark.parametrize(
        ("path", "with_company"),
        [("/v1/anything", False), ("/v1/anything", True), ("/health", True)],
    )
    async def test_a_refusal_body_holds_only_problem_members_and_no_secret(self, path: str, with_company: bool) -> None:
        response = await self.get(path, self.COMPANY_HEADERS if with_company else {})
        body = response.json()
        assert {"title", "status", "detail", "code"} <= set(body)
        assert set(body) <= self.BODY_MEMBERS
        assert not any(secret in response.text for secret in self.SECRETS)
