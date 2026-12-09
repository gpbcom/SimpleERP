from __future__ import annotations

import os
import shutil
import signal
import socket
import subprocess
import time
from inspect import iscoroutinefunction
from pathlib import Path
from typing import ClassVar, List, Tuple

import httpx
import pytest
from fastapi import FastAPI
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_devops.api.lifespan import AppLifespan
from erp_devops.service.jobs.vulnerability_deadline_alert_job import VulnerabilityDeadlineAlertJob
from erp_devops.service.platform.exceptions.configuration_errors import SEConfigurationInvalidError
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from tests.api.v1.agent.devops_agent.helpers import a_run


class TestAppFactory:
    SERVICE_FOLDER: ClassVar[Path] = Path(__file__).resolve().parents[2]
    WAIT_S: ClassVar[float] = 40.0
    CANARY: ClassVar[str] = "canary-9d1c7e52-do-not-print"
    TAG_DESCRIPTIONS: ClassVar[List[Tuple[str, str]]] = [
        ("health", "Whether the service is alive."),
        ("intake-requests", "The bug or feature requests of the customers (E-F25-01)."),
        ("user-features", "The USER features filed on GitHub (E-F25-02)."),
        ("user-tickets", "The USER tickets filed on GitHub and their draft (E-F25-03)."),
        ("agent-runs", "The runs of the agents and the reads they ask (BR-F25-11)."),
        ("agent-rights", "The rights of the agents (UC-F25-17)."),
        ("audit", "The audit trail of the agents (UC-F25-17)."),
        ("copies", "The masked copies of a company for a run (D442, BR-F25-04)."),
        ("costs", "What the requests cost the agents (UC-F25-18)."),
        ("budgets", "The budgets of the requests, run admission and notices (D398)."),
        ("quality", "The quality of the agents' work (UC-F25-19)."),
        ("request-statuses", "Where the requests stand, their notices and the factory offer."),
        ("request-votes", "The declined requests that stay public as votes (UC-F25-24)."),
        ("vulnerability-cases", "The vulnerability cases handled under the CRA (UC-F25-22)."),
    ]

    def free_port(self) -> int:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind(("127.0.0.1", 0))
            return int(sock.getsockname()[1])

    def command(self, port: int) -> List[str]:
        return [
            "uv",
            "run",
            "--package",
            "devops",
            "uvicorn",
            "--factory",
            "erp_devops.api.app:AppFactory.create",
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
        ]

    def launch(self, folder: Path, port: int) -> subprocess.Popen[str]:
        return subprocess.Popen(
            self.command(port),
            cwd=folder,
            env={**os.environ},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

    def wait_for_health(self, child: subprocess.Popen[str], port: int) -> httpx.Response:
        limit = time.monotonic() + self.WAIT_S
        while time.monotonic() < limit:
            assert child.poll() is None, "The server stopped before it answered."
            try:
                return httpx.get(f"http://127.0.0.1:{port}/v1/health", timeout=2.0)
            except httpx.TransportError:
                time.sleep(0.25)
        raise AssertionError("The server never answered /v1/health.")

    def reap(self, child: subprocess.Popen[str]) -> str:
        if child.poll() is None:
            child.kill()
        output, _ = child.communicate(timeout=self.WAIT_S)
        return output

    def built(self) -> FastAPI:
        return AppFactory(DevOpsConfig()).build()

    @pytest.fixture
    def client(self, tmp_path: Path) -> TestClient:
        store = StoreConfig(
            runs_path=str(tmp_path / "runs.jsonl"),
            rights_path=str(tmp_path / "rights.jsonl"),
            audit_path=str(tmp_path / "audit.jsonl"),
        )
        return TestClient(AppFactory(DevOpsConfig(store=store)).build())

    @pytest.mark.parametrize(
        "path",
        ["/v1/agent-runs", "/v1/agent-runs/{run_id}", "/v1/agent-runs/reads", "/v1/agent-rights", "/v1/audit"],
    )
    def test_the_openapi_document_lists_the_agent_routes(self, client: TestClient, path: str) -> None:
        assert path in client.get("/openapi.json").json()["paths"]

    def test_the_health_route_is_still_served(self, client: TestClient) -> None:
        assert client.get("/v1/health").status_code == 200

    def test_a_run_posted_through_the_application_is_found_in_the_audit(self, client: TestClient) -> None:
        assert client.post("/v1/agent-runs", json=a_run()).status_code == 201
        entries = client.get("/v1/audit").json()["entries"]
        assert entries[0]["kind"] == "run-recorded"
        assert entries[0]["run_id"] == "run-0001"

    def test_the_run_files_are_written_at_the_configured_paths(self, client: TestClient, tmp_path: Path) -> None:
        client.post("/v1/agent-runs", json=a_run())
        assert (tmp_path / "runs.jsonl").is_file()
        assert (tmp_path / "audit.jsonl").is_file()

    def test_build_returns_a_fastapi_application(self) -> None:
        assert isinstance(self.built(), FastAPI)

    def test_every_call_builds_a_new_application(self) -> None:
        assert self.built() is not self.built()

    def test_every_route_is_served_under_v1_and_tagged(self) -> None:
        paths = self.built().openapi()["paths"]
        assert paths
        assert all(path.startswith("/v1/") for path in paths)
        assert all(operation["tags"] for operations in paths.values() for operation in operations.values())

    def test_the_services_are_built_once_and_stored_on_the_state(self) -> None:
        application = self.built()
        names = (
            "logger",
            "health_service",
            "request_service",
            "user_ticket_service",
            "user_feature_service",
            "devops_agent_service",
            "audit_service",
            "budget_service",
            "request_status_service",
            "request_vote_service",
            "copy_service",
            "cost_service",
            "quality_service",
            "vulnerability_case_service",
        )
        for name in names:
            assert getattr(application.state, name) is not None

    @pytest.mark.parametrize("name", ["intake_service", "request_reader", "issue_reader"])
    def test_the_old_state_names_are_gone(self, name: str) -> None:
        assert not hasattr(self.built().state, name)

    @pytest.mark.parametrize("path", ["/v1/copies", "/v1/copies/{run_id}", "/v1/copies/{run_id}/mcp-config"])
    def test_the_openapi_document_lists_the_copies_routes(self, client: TestClient, path: str) -> None:
        assert path in client.get("/openapi.json").json()["paths"]

    @pytest.mark.parametrize(
        "path",
        [
            "/v1/costs/requests",
            "/v1/costs/requests/{request_id}",
            "/v1/requests/{request_id}/budget",
            "/v1/requests/{request_id}/run-admission",
            "/v1/budget-notices",
            "/v1/quality",
        ],
    )
    def test_the_openapi_document_lists_the_costs_budgets_and_quality_routes(
        self, client: TestClient, path: str
    ) -> None:
        assert path in client.get("/openapi.json").json()["paths"]

    @pytest.mark.parametrize(
        "path",
        [
            "/v1/request-statuses/github-events",
            "/v1/request-statuses",
            "/v1/request-statuses/notices",
            "/v1/request-statuses/{request_id}",
            "/v1/request-statuses/{request_id}/factory-offer",
            "/v1/request-votes",
            "/v1/request-votes/public",
            "/v1/request-votes/{request_id}",
        ],
    )
    def test_the_openapi_document_lists_the_request_status_and_vote_routes(self, client: TestClient, path: str) -> None:
        assert path in client.get("/openapi.json").json()["paths"]

    def test_the_budget_files_are_written_beside_the_runs_file(self, client: TestClient, tmp_path: Path) -> None:
        client.put("/v1/requests/7/budget", json={"amount_eur": "10.00"}, headers={"X-SimpleERP-Role": "maintainer"})
        assert (tmp_path / "budgets.jsonl").is_file()

    @pytest.mark.parametrize(
        "path",
        [
            "/v1/vulnerability-cases",
            "/v1/vulnerability-cases/{advisory}",
            "/v1/vulnerability-cases/{advisory}/history",
            "/v1/vulnerability-cases/{advisory}/confirmation",
            "/v1/vulnerability-cases/{advisory}/closure",
            "/v1/vulnerability-cases/{advisory}/reports/{deadline}",
            "/v1/vulnerability-cases/{advisory}/fix",
            "/v1/vulnerability-cases/{advisory}/disclosure",
        ],
    )
    def test_the_openapi_document_lists_the_vulnerability_case_routes(self, client: TestClient, path: str) -> None:
        assert path in client.get("/openapi.json").json()["paths"]

    def test_the_openapi_tags_include_the_vulnerability_cases(self) -> None:
        tags = {tag["name"]: tag["description"] for tag in self.built().openapi()["tags"]}
        assert tags["vulnerability-cases"] == "The vulnerability cases handled under the CRA (UC-F25-22)."

    def test_the_openapi_tags_are_the_kebab_case_ones_in_order_and_every_operation_carries_one(self) -> None:
        document = self.built().openapi()
        assert [tag["name"] for tag in document["tags"]] == [name for name, _ in self.TAG_DESCRIPTIONS]
        assert [(tag["name"], tag["description"]) for tag in document["tags"]] == self.TAG_DESCRIPTIONS
        names = {tag["name"] for tag in document["tags"]}
        for operations in document["paths"].values():
            for operation in operations.values():
                assert len(operation["tags"]) == 1
                assert operation["tags"][0] in names

    def test_the_vulnerability_case_routes_answer_a_role_before_anything(self, client: TestClient) -> None:
        assert client.get("/v1/vulnerability-cases").status_code == 403
        assert client.get("/v1/vulnerability-cases", headers={"X-SimpleERP-Role": "maintainer"}).status_code == 200

    def test_the_lifespan_holds_the_deadline_alert_job_at_the_configured_interval(self) -> None:
        lifespan = self.built().router.lifespan_context
        assert isinstance(lifespan, AppLifespan)
        jobs = [job for job in lifespan.jobs if isinstance(job, VulnerabilityDeadlineAlertJob)]
        assert len(jobs) == 1
        assert jobs[0].interval_s == float(DevOpsConfig().vulnerability_cases.alert_interval_s)

    def test_the_mcp_server_is_mounted_at_mcp(self) -> None:
        mounts = [getattr(route, "path", "") for route in self.built().routes if getattr(route, "path", "") == "/mcp"]
        assert mounts == ["/mcp"]

    def endpoint_routes(self, app: FastAPI) -> List[APIRoute]:
        found: List[APIRoute] = []
        for route in app.routes:
            original = getattr(route, "original_router", None)
            for inner in original.routes if original is not None else [route]:
                if isinstance(inner, APIRoute):
                    found.append(inner)
        return found

    def test_every_endpoint_function_is_a_coroutine_function(self) -> None:
        routes = self.endpoint_routes(self.built())
        assert len(routes) == 49
        assert all(iscoroutinefunction(route.endpoint) for route in routes)

    def test_create_returns_a_fastapi_application(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(self.SERVICE_FOLDER)
        assert isinstance(AppFactory.create(), FastAPI)

    def test_uvicorn_serves_the_factory_and_exits_cleanly_on_sigterm(self) -> None:
        port = self.free_port()
        child = self.launch(self.SERVICE_FOLDER, port)
        try:
            reply = self.wait_for_health(child, port)
            assert reply.status_code == 200
            assert reply.json() == {"status": "ok"}
            child.send_signal(signal.SIGTERM)
            code = child.wait(timeout=self.WAIT_S)
            assert code in (0, -signal.SIGTERM, 128 + signal.SIGTERM)
        finally:
            self.reap(child)

    def test_an_unknown_configuration_key_stops_the_service_before_it_listens(self, tmp_path: Path) -> None:
        shutil.copytree(self.SERVICE_FOLDER / "conf", tmp_path / "conf")
        (tmp_path / "conf" / "app.yaml").write_text(f"unexpected_key: {self.CANARY}\n", encoding="utf-8")
        child = self.launch(tmp_path, self.free_port())
        try:
            child.wait(timeout=self.WAIT_S)
        finally:
            output = self.reap(child)
        assert child.returncode != 0
        assert "Uvicorn running on" not in output
        assert self.CANARY not in output

    async def test_an_invalid_configuration_raises_before_the_application_exists_inside_a_running_loop(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        shutil.copytree(self.SERVICE_FOLDER / "conf", tmp_path / "conf")
        (tmp_path / "conf" / "app.yaml").write_text(f"unexpected_key: {self.CANARY}\n", encoding="utf-8")
        monkeypatch.chdir(tmp_path)
        with pytest.raises(SEConfigurationInvalidError):
            AppFactory.create()

    async def test_the_created_application_reports_ok_over_asgi(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.chdir(self.SERVICE_FOLDER)
        application = AppFactory.create()
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url="http://x") as client:
            reply = await client.get("/v1/health")
        assert reply.status_code == 200
        assert reply.json() == {"status": "ok"}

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
