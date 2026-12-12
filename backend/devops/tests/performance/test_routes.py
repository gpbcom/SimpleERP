from __future__ import annotations

import shutil
from datetime import UTC, datetime, timedelta
from time import perf_counter
from typing import ClassVar, Dict, List, Tuple

import httpx

from erp_devops.api.app import AppFactory
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.request.intake import IntakeConfig


class TestRoutes:
    """The tests of the speed of the routes that list, on tables of 100,000 rows.

    Attributes:
        CALLS (int): The number of calls made to each route.
        BUDGET_S (float): The time within which 95 % of the calls to a route must answer, in seconds.
        ROUTES (Tuple[Tuple[str, str], ...]): Each route with the role that calls it.
    """

    CALLS: ClassVar[int] = 100
    BUDGET_S: ClassVar[float] = 0.3
    ROUTES: ClassVar[Tuple[Tuple[str, str], ...]] = (
        ("/v1/intake/requests?limit=50", "maintainer"),
        ("/v1/intake/requests?limit=50&company=C1&kind=bug", "maintainer"),
        ("/v1/intake/user-tickets?limit=50", "maintainer"),
        ("/v1/intake/user-features?limit=50", "maintainer"),
        ("/v1/request-statuses?limit=50", "owner"),
        ("/v1/request-statuses/notices?limit=50", "owner"),
        ("/v1/request-statuses/2/comments", "owner"),
        ("/v1/request-votes?limit=50", "owner"),
        ("/v1/request-votes/public?limit=50", "owner"),
        ("/v1/budget-notices?page=1", "maintainer"),
        ("/v1/costs/requests?page=1", "maintainer"),
        ("/v1/costs/requests/7", "maintainer"),
        ("/v1/agent-runs?request=7", "maintainer"),
        ("/v1/audit?limit=50", "maintainer"),
        ("/v1/audit?kind=read&limit=50", "maintainer"),
        ("/v1/audit?request=7&limit=50", "maintainer"),
    )

    async def test_95_percent_of_100_calls_to_each_route_that_lists_answer_within_300_ms(
        self, filled, database_config, secrets_dir, stand_in, postgres_server, service_folder, tmp_path, monkeypatch
    ) -> None:
        """Check that 95 % of 100 calls to each listing route, and the quality route, answer within the budget.

        Args:
            filled (Dict[str, Union[str, int]]): The filled tables and the connection of their owner.
            database_config (DatabaseConfig): The configuration of the database of the test.
            secrets_dir (Path): The folder of the password files.
            stand_in (StandInServer): The stand-in of GitHub.
            postgres_server (PostgresServer): The server that writes the settings of the database.
            service_folder (Path): The service folder, which holds the ``conf/`` that is copied.
            tmp_path (Path): The temporary folder, which becomes the working folder.
            monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.

        Notes:
            - The application reads ``conf/databases.yaml`` of the working folder, so it is written in ``tmp_path``.
            - A route that does not answer 200 on its first call is reported as failed, and not timed.
        """
        shutil.copytree(service_folder / "conf", tmp_path / "conf")
        postgres_server.write_settings(tmp_path / "conf" / "databases.yaml", database_config.name)
        monkeypatch.chdir(tmp_path)
        config = DevOpsConfig(
            intake=IntakeConfig(secrets_dir=secrets_dir, retry_base_wait_ms=1),
            github=GithubAppConfig(api_url=stand_in.url, app_id=1, installation_id=1),
            database=DatabaseChoice(name=database_config.name),
        )
        application = AppFactory(config).build()
        now = datetime.now(UTC)
        quality = f"/v1/quality?from={(now - timedelta(days=7)).isoformat()}&to={now.isoformat()}"
        routes = (*self.ROUTES, (quality.replace("+", "%2B"), "maintainer"))
        slow: Dict[str, str] = {}
        async with application.router.lifespan_context(application):
            transport = httpx.ASGITransport(app=application)
            async with httpx.AsyncClient(transport=transport, base_url="http://probe") as client:
                for path, role in routes:
                    headers = {"X-SimpleERP-Role": role, "X-SimpleERP-Company": "C2"}
                    first = await client.get(path, headers=headers)
                    if first.status_code != 200:
                        slow[path] = f"answered {first.status_code}"
                        continue
                    times: List[float] = []
                    for _ in range(self.CALLS):
                        started = perf_counter()
                        await client.get(path, headers=headers)
                        times.append(perf_counter() - started)
                    p95 = sorted(times)[int(self.CALLS * 0.95) - 1]
                    if p95 > self.BUDGET_S:
                        slow[path] = f"95 % within {p95 * 1000:.0f} ms"
        assert slow == {}
