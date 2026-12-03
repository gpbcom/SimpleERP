from __future__ import annotations

import logging
from pathlib import Path

import pytest
from fastapi import FastAPI

from erp_devops.api.app_factory import AppFactory
from erp_devops.api.app_lifespan import AppLifespan
from erp_devops.api.copy_mcp_servers.copy_mcp_server import CopyMcpServer
from erp_devops.models.copies_configs.copies_config import CopiesConfig
from erp_devops.service.assemblies.copy_services import CopyServices


class TestAppLifespan:
    async def test_entering_and_leaving_log_the_start_then_the_stop_at_info(
        self, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.INFO)
        application = FastAPI(lifespan=AppLifespan())
        async with application.router.lifespan_context(application):
            during = [r for r in caplog.records if r.levelno == logging.INFO]
            assert any("start" in r.getMessage().lower() for r in during)
            assert not any("stop" in r.getMessage().lower() for r in during)
        info_messages = [r.getMessage().lower() for r in caplog.records if r.levelno == logging.INFO]
        assert any("stop" in message for message in info_messages)

    async def test_a_logger_given_to_the_lifespan_receives_its_messages(self, caplog: pytest.LogCaptureFixture) -> None:
        caplog.set_level(logging.INFO)
        own = logging.getLogger("devops.tests.own_lifespan_logger")
        application = FastAPI(lifespan=AppLifespan(logger=own))
        async with application.router.lifespan_context(application):
            pass
        assert {r.name for r in caplog.records if r.levelno == logging.INFO} == {own.name}

    async def test_the_mcp_session_manager_runs_while_the_application_serves(self, tmp_path: Path) -> None:
        services = CopyServices(
            CopiesConfig(masking_catalog_path=AppFactory.SERVICE_ROOT / "conf/catalogs/masking.yaml")
        )
        server = CopyMcpServer(services.read_service)
        application = FastAPI(lifespan=AppLifespan(mcp_server=server))
        async with application.router.lifespan_context(application):
            assert server.mcp.session_manager._task_group is not None  # noqa: SLF001
        assert server.mcp.session_manager._task_group is None  # noqa: SLF001
