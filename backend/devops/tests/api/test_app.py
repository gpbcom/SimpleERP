from __future__ import annotations

import os
import shutil
import signal
import socket
import subprocess
import time
from inspect import iscoroutinefunction
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List, Tuple

import httpx
import pytest
from fastapi import FastAPI
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_devops.api.lifespan import AppLifespan
from erp_devops.service.jobs.database_job import DatabaseJob
from erp_devops.service.jobs.vulnerability_deadline_alert_job import VulnerabilityDeadlineAlertJob
from erp_devops.service.platform.exceptions.configuration_errors import SEConfigurationInvalidError
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.agent.devops_agent.helpers import a_run
from tests.support.postgres.postgres_server import PostgresServer


class TestAppFactory:
    """The tests of the application factory: the application it builds, its routes and its run under uvicorn.

    Attributes:
        SERVICE_FOLDER (ClassVar[Path]): The folder of the devops service, where ``conf/`` is.
        WAIT_S (ClassVar[float]): The seconds a launched server is given to answer or to stop.
        CANARY (ClassVar[str]): A value that must not appear in the output of a service that refused its configuration.
        TAG_DESCRIPTIONS (ClassVar[List[Tuple[str, str]]]): The tags the OpenAPI document must list, with their
            descriptions, in order.
    """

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
        """Find a free TCP port of the loopback address.

        Returns:
            int: A port that no process listened on when it was asked.
        """
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.bind(("127.0.0.1", 0))
            return int(sock.getsockname()[1])

    def command(self, port: int) -> List[str]:
        """Build the command line that serves the application factory with uvicorn.

        Args:
            port (int): The port uvicorn listens on.

        Returns:
            List[str]: The command and its arguments.

        Notes:
            - ``--project`` names the service folder, because the child runs in a temporary working folder that has
              no ``pyproject.toml`` above it.
        """
        return [
            "uv",
            "run",
            "--project",
            str(self.SERVICE_FOLDER),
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

    def environment(self, database_config: DatabaseConfig, secrets_dir: Path) -> Dict[str, str]:
        """Build the environment variables that point a launched service at the database of the test.

        Args:
            database_config (DatabaseConfig): The database of the test.
            secrets_dir (Path): The folder of the password files.

        Returns:
            Dict[str, str]: The variables to add to the environment of the service.

        Notes:
            - The choice names the database only: the rest is read from the ``conf/databases.yaml`` of the working
              folder of the service, which ``service_folder_for`` writes.
        """
        return {
            "ERP__DATABASE__NAME": database_config.name,
            "ERP__INTAKE__SECRETS_DIR": str(secrets_dir),
        }

    def service_folder_for(
        self, postgres_server: PostgresServer, database_config: DatabaseConfig, folder: Path
    ) -> Path:
        """Copy the configuration of the service to a folder and declare the database of the test in it.

        Args:
            postgres_server (PostgresServer): The server that writes the settings.
            database_config (DatabaseConfig): The database of the test.
            folder (Path): The empty folder that becomes the working folder of the service.

        Returns:
            Path: The working folder of the service.
        """
        shutil.copytree(self.SERVICE_FOLDER / "conf", folder / "conf")
        postgres_server.write_settings(folder / "conf" / "databases.yaml", database_config.name)
        return folder

    def launch(self, folder: Path, port: int, extra: Dict[str, str]) -> subprocess.Popen[str]:
        """Start the service as a child process, with its output captured.

        Args:
            folder (Path): The working folder of the process.
            port (int): The port uvicorn listens on.
            extra (Dict[str, str]): The variables added to the environment of the process.

        Returns:
            subprocess.Popen[str]: The running child process.
        """
        return subprocess.Popen(
            self.command(port),
            cwd=folder,
            env={**os.environ, **extra},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )

    def wait_for_health(self, child: subprocess.Popen[str], port: int) -> httpx.Response:
        """Poll the health route of a launched service until it answers.

        Args:
            child (subprocess.Popen[str]): The launched service.
            port (int): The port the service listens on.

        Returns:
            httpx.Response: The first answer of the health route.

        Raises:
            AssertionError: When the process stops first, or when no answer comes within ``WAIT_S`` seconds.
        """
        limit = time.monotonic() + self.WAIT_S
        while time.monotonic() < limit:
            assert child.poll() is None, "The server stopped before it answered."
            try:
                return httpx.get(f"http://127.0.0.1:{port}/v1/health", timeout=2.0)
            except httpx.TransportError:
                time.sleep(0.25)
        raise AssertionError("The server never answered /v1/health.")

    def reap(self, child: subprocess.Popen[str]) -> str:
        """Kill the child process if it still runs, and collect its output.

        Args:
            child (subprocess.Popen[str]): The launched service.

        Returns:
            str: Everything the process wrote to its output.
        """
        if child.poll() is None:
            child.kill()
        output, _ = child.communicate(timeout=self.WAIT_S)
        return output

    def built(self) -> FastAPI:
        """Build a new application from the default configuration.

        Returns:
            FastAPI: The application, whose lifespan has not started.
        """
        return AppFactory(DevOpsConfig()).build()

    @pytest.fixture
    def client(self, devops_config: DevOpsConfig) -> Iterator[TestClient]:
        """Start an application built on the configuration of the test, and yield a client of it.

        Args:
            devops_config (DevOpsConfig): The configuration of the test.

        Yields:
            TestClient: The client of the running application, closed when the test ends.
        """
        with TestClient(AppFactory(devops_config).build()) as test_client:
            yield test_client

    @pytest.mark.parametrize(
        "path",
        ["/v1/agent-runs", "/v1/agent-runs/{run_id}", "/v1/agent-runs/reads", "/v1/agent-rights", "/v1/audit"],
    )
    def test_the_openapi_document_lists_the_agent_routes(self, client: TestClient, path: str) -> None:
        """Check that the OpenAPI document lists each route of the agent runs, rights and audit.

        Args:
            client (TestClient): The client of the application.
            path (str): The route that must be listed.
        """
        assert path in client.get("/openapi.json").json()["paths"]

    def test_the_health_route_is_still_served(self, client: TestClient) -> None:
        """Check that ``/v1/health`` answers with HTTP 200.

        Args:
            client (TestClient): The client of the application.
        """
        assert client.get("/v1/health").status_code == 200

    def test_a_run_posted_through_the_application_is_found_in_the_audit(self, client: TestClient) -> None:
        """Check that a run posted to the application is created and is the first entry of the audit trail.

        Args:
            client (TestClient): The client of the application.
        """
        assert client.post("/v1/agent-runs", json=a_run()).status_code == 201
        entries = client.get("/v1/audit").json()["entries"]
        assert entries[0]["kind"] == "run-recorded"
        assert entries[0]["run_id"] == "run-0001"

    def test_a_run_written_is_still_read_once_the_application_is_stopped_and_started_again(
        self, devops_config: DevOpsConfig
    ) -> None:
        """Check that a run written by one application is read back by a second one built on the same database.

        Args:
            devops_config (DevOpsConfig): The configuration of the test.
        """
        with TestClient(AppFactory(devops_config).build()) as first:
            assert first.post("/v1/agent-runs", json=a_run()).status_code == 201
        with TestClient(AppFactory(devops_config).build()) as second:
            reply = second.get("/v1/agent-runs/run-0001", headers={"X-SimpleERP-Role": "maintainer"})
        assert reply.status_code == 200
        assert reply.json()["run_id"] == "run-0001"

    def test_nothing_is_written_below_the_data_folder(self, client: TestClient) -> None:
        """Check that posting a run and setting a budget leave the files under the ``data`` folder unchanged.

        Args:
            client (TestClient): The client of the application.
        """
        folder = self.SERVICE_FOLDER / "data"
        before = sorted(folder.rglob("*")) if folder.exists() else []
        client.post("/v1/agent-runs", json=a_run())
        client.put("/v1/requests/7/budget", json={"amount_eur": "10.00"}, headers={"X-SimpleERP-Role": "maintainer"})
        assert (sorted(folder.rglob("*")) if folder.exists() else []) == before

    def test_build_returns_a_fastapi_application(self) -> None:
        """Check that ``build`` returns a ``FastAPI`` instance."""
        assert isinstance(self.built(), FastAPI)

    def test_every_call_builds_a_new_application(self) -> None:
        """Check that two calls to ``build`` return two different applications."""
        assert self.built() is not self.built()

    def test_every_route_is_served_under_v1_and_tagged(self) -> None:
        """Check that every path of the OpenAPI document starts with ``/v1/`` and every operation has a tag."""
        paths = self.built().openapi()["paths"]
        assert paths
        assert all(path.startswith("/v1/") for path in paths)
        assert all(operation["tags"] for operations in paths.values() for operation in operations.values())

    def test_the_services_are_built_once_and_stored_on_the_state(self) -> None:
        """Check that the application state holds the logger and each of the services."""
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
        """Check that the application state no longer holds a name of the former layout.

        Args:
            name (str): The old name of the state attribute.
        """
        assert not hasattr(self.built().state, name)

    @pytest.mark.parametrize("path", ["/v1/copies", "/v1/copies/{run_id}", "/v1/copies/{run_id}/mcp-config"])
    def test_the_openapi_document_lists_the_copies_routes(self, client: TestClient, path: str) -> None:
        """Check that the OpenAPI document lists each route of the copies.

        Args:
            client (TestClient): The client of the application.
            path (str): The route that must be listed.
        """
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
        """Check that the OpenAPI document lists each route of the costs, the budgets and the quality.

        Args:
            client (TestClient): The client of the application.
            path (str): The route that must be listed.
        """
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
        """Check that the OpenAPI document lists each route of the request statuses and the request votes.

        Args:
            client (TestClient): The client of the application.
            path (str): The route that must be listed.
        """
        assert path in client.get("/openapi.json").json()["paths"]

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
        """Check that the OpenAPI document lists each route of the vulnerability cases.

        Args:
            client (TestClient): The client of the application.
            path (str): The route that must be listed.
        """
        assert path in client.get("/openapi.json").json()["paths"]

    def test_the_openapi_tags_include_the_vulnerability_cases(self) -> None:
        """Check that the OpenAPI document describes the ``vulnerability-cases`` tag as the CRA cases."""
        tags = {tag["name"]: tag["description"] for tag in self.built().openapi()["tags"]}
        assert tags["vulnerability-cases"] == "The vulnerability cases handled under the CRA (UC-F25-22)."

    def test_the_openapi_tags_are_the_kebab_case_ones_in_order_and_every_operation_carries_one(self) -> None:
        """Check that the OpenAPI tags are the expected ones, in order, and that each operation carries exactly one."""
        document = self.built().openapi()
        assert [tag["name"] for tag in document["tags"]] == [name for name, _ in self.TAG_DESCRIPTIONS]
        assert [(tag["name"], tag["description"]) for tag in document["tags"]] == self.TAG_DESCRIPTIONS
        names = {tag["name"] for tag in document["tags"]}
        for operations in document["paths"].values():
            for operation in operations.values():
                assert len(operation["tags"]) == 1
                assert operation["tags"][0] in names

    def test_the_vulnerability_case_routes_answer_a_role_before_anything(self, client: TestClient) -> None:
        """Check that the vulnerability case list is refused with HTTP 403 without a role and served to a maintainer.

        Args:
            client (TestClient): The client of the application.
        """
        assert client.get("/v1/vulnerability-cases").status_code == 403
        assert client.get("/v1/vulnerability-cases", headers={"X-SimpleERP-Role": "maintainer"}).status_code == 200

    def test_the_lifespan_holds_the_deadline_alert_job_at_the_configured_interval(self) -> None:
        """Check that the lifespan holds one deadline alert job, which runs at the configured interval."""
        lifespan = self.built().router.lifespan_context
        assert isinstance(lifespan, AppLifespan)
        jobs = [job for job in lifespan.jobs if isinstance(job, VulnerabilityDeadlineAlertJob)]
        assert len(jobs) == 1
        assert jobs[0].interval_s == float(DevOpsConfig().vulnerability_cases.alert_interval_s)

    def test_the_database_job_comes_first_in_the_lifespan_and_connects_to_nothing_before_the_start(self) -> None:
        """Check that the first job of the lifespan is the database job, whose engine is not yet open."""
        lifespan = self.built().router.lifespan_context
        assert isinstance(lifespan, AppLifespan)
        assert isinstance(lifespan.jobs[0], DatabaseJob)
        assert lifespan.jobs[0].database.engine is None
        assert lifespan.jobs[0].choice == DatabaseChoice()

    def test_the_mcp_server_is_mounted_at_mcp(self) -> None:
        """Check that exactly one route of the application is mounted at ``/mcp``."""
        mounts = [getattr(route, "path", "") for route in self.built().routes if getattr(route, "path", "") == "/mcp"]
        assert mounts == ["/mcp"]

    def endpoint_routes(self, app: FastAPI) -> List[APIRoute]:
        """Collect the API routes of an application, looking inside its mounted routers.

        Args:
            app (FastAPI): The application to read.

        Returns:
            List[APIRoute]: The routes that serve an endpoint.
        """
        found: List[APIRoute] = []
        for route in app.routes:
            original = getattr(route, "original_router", None)
            for inner in original.routes if original is not None else [route]:
                if isinstance(inner, APIRoute):
                    found.append(inner)
        return found

    def test_every_endpoint_function_is_a_coroutine_function(self) -> None:
        """Check that the application serves 49 endpoints and that each one is a coroutine function."""
        routes = self.endpoint_routes(self.built())
        assert len(routes) == 49
        assert all(iscoroutinefunction(route.endpoint) for route in routes)

    def test_create_returns_a_fastapi_application(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that ``create``, run from the service folder, returns a ``FastAPI`` instance.

        Args:
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        monkeypatch.chdir(self.SERVICE_FOLDER)
        assert isinstance(AppFactory.create(), FastAPI)

    def test_uvicorn_serves_the_factory_and_exits_cleanly_on_sigterm(
        self, postgres_server: PostgresServer, database_config: DatabaseConfig, secrets_dir: Path, tmp_path: Path
    ) -> None:
        """Check that uvicorn serves the factory, answers ``ok`` on the health route and stops cleanly on SIGTERM.

        Args:
            postgres_server (PostgresServer): The server that writes the settings of the database.
            database_config (DatabaseConfig): The database of the test.
            secrets_dir (Path): The folder of the password files.
            tmp_path (Path): The folder that becomes the working folder of the service.
        """
        port = self.free_port()
        folder = self.service_folder_for(postgres_server, database_config, tmp_path / "service")
        child = self.launch(folder, port, self.environment(database_config, secrets_dir))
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
        """Check that an unknown configuration key stops the service before it listens or prints the value.

        Args:
            tmp_path (Path): The folder that holds the copy of the configuration.
        """
        shutil.copytree(self.SERVICE_FOLDER / "conf", tmp_path / "conf")
        (tmp_path / "conf" / "app.yaml").write_text(f"unexpected_key: {self.CANARY}\n", encoding="utf-8")
        child = self.launch(tmp_path, self.free_port(), {})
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
        """Check that ``create`` raises the configuration error for an unknown key, even inside a running event loop.

        Args:
            tmp_path (Path): The folder that holds the copy of the configuration.
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        shutil.copytree(self.SERVICE_FOLDER / "conf", tmp_path / "conf")
        (tmp_path / "conf" / "app.yaml").write_text(f"unexpected_key: {self.CANARY}\n", encoding="utf-8")
        monkeypatch.chdir(tmp_path)
        with pytest.raises(SEConfigurationInvalidError):
            AppFactory.create()

    async def test_the_created_application_reports_ok_over_asgi(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Check that the application made by ``create`` answers ``ok`` on the health route over ASGI.

        Args:
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.
        """
        monkeypatch.chdir(self.SERVICE_FOLDER)
        application = AppFactory.create()
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=application), base_url="http://x") as client:
            reply = await client.get("/v1/health")
        assert reply.status_code == 200
        assert reply.json() == {"status": "ok"}

    async def test_the_health_route_lives_under_v1(self) -> None:
        """Check that the health route answers on ``/v1/health`` and is not served at ``/health``."""
        transport = httpx.ASGITransport(app=self.built())
        async with httpx.AsyncClient(transport=transport, base_url="http://probe") as client:
            versioned = await client.get("/v1/health")
            unversioned = await client.get("/health")
        assert versioned.status_code == 200
        assert versioned.json() == {"status": "ok"}
        assert unversioned.status_code == 404

    async def test_the_lifespan_runs_when_the_application_starts_and_stops(self, devops_config: DevOpsConfig) -> None:
        """Check that the application answers the health route while its lifespan context is open.

        Args:
            devops_config (DevOpsConfig): The configuration of the test.
        """
        application = AppFactory(devops_config).build()
        async with application.router.lifespan_context(application):
            transport = httpx.ASGITransport(app=application)
            async with httpx.AsyncClient(transport=transport, base_url="http://probe") as client:
                reply = await client.get("/v1/health")
        assert reply.status_code == 200
