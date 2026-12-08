from __future__ import annotations

import asyncio
import logging
from datetime import datetime
from pathlib import Path
from typing import List

import pytest
from fastapi import FastAPI

from erp_devops.api.app import AppFactory
from erp_devops.api.copy_mcp_server.copy_mcp_server import CopyMcpServer
from erp_devops.api.lifespan import AppLifespan
from erp_devops.service.copy.copy import CopyService
from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.schema.requests.github.vulnerability_case.change import VulnerabilityCaseChange
from erp_models.schema.requests.github.vulnerability_case.creation import VulnerabilityCaseCreation
from tests.api.v1.vulnerability_case.vulnerability_case.helpers import RecordingAdvisories, build_service
from tests.service.jobs.recording_vulnerability_deadline_alert_job import RecordingJob


class TestAppLifespan:
    def creation(self) -> VulnerabilityCaseCreation:
        return VulnerabilityCaseCreation(
            advisory="GHSA-abcd-efgh-ijkl", severity="high", exploited=True, changed_by="maintainer"
        )

    def confirmation(self) -> VulnerabilityCaseChange:
        return VulnerabilityCaseChange(exploited=True, changed_by="maintainer")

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
        copy_service = CopyService(
            CopiesConfig(masking_catalog_path=AppFactory.SERVICE_ROOT / "conf/catalogs/masking.yaml")
        )
        server = CopyMcpServer(copy_service)
        application = FastAPI(lifespan=AppLifespan(mcp_server=server))
        async with application.router.lifespan_context(application):
            assert server.mcp.session_manager._task_group is not None  # noqa: SLF001
        assert server.mcp.session_manager._task_group is None  # noqa: SLF001

    async def a_job(self, tmp_path: Path, events: List[str], fail: bool = False) -> RecordingJob:
        tmp_path.mkdir(parents=True, exist_ok=True)
        moment = [datetime.fromisoformat("2026-11-12T09:00:00+00:00")]
        service = build_service(tmp_path, RecordingAdvisories(tmp_path / "secrets"), moment, alert_before_h=48)
        await service.create(self.creation())
        await service.confirm("GHSA-abcd-efgh-ijkl", self.confirmation())
        job = RecordingJob(service, 0.01, events, fail=fail)
        return job

    async def test_a_job_is_initialised_at_the_start_and_closed_at_the_stop(self, tmp_path: Path) -> None:
        events: List[str] = []
        job = await self.a_job(tmp_path, events)
        application = FastAPI(lifespan=AppLifespan(jobs=[job]))
        async with application.router.lifespan_context(application):
            assert events[0] == "initialize"
            assert "close" not in events
        assert events.index("close") < events.index("run-ended")
        assert events.count("initialize") == 1
        assert events.count("close") == 1

    async def test_a_job_runs_while_the_application_serves(self, tmp_path: Path) -> None:
        events: List[str] = []
        job = await self.a_job(tmp_path, events)
        application = FastAPI(lifespan=AppLifespan(jobs=[job]))
        async with application.router.lifespan_context(application):
            for _ in range(200):
                if job.alert_count:
                    break
                await asyncio.sleep(0.01)
            assert "run" in events
            assert "run-ended" not in events
            assert job.alert_count == 1

    async def test_a_job_is_closed_and_its_task_ends_when_the_application_fails_while_serving(
        self, tmp_path: Path
    ) -> None:
        events: List[str] = []
        job = await self.a_job(tmp_path, events)
        application = FastAPI(lifespan=AppLifespan(jobs=[job]))
        with pytest.raises(RuntimeError):
            async with application.router.lifespan_context(application):
                raise RuntimeError("The application failed.")
        assert "close" in events
        assert "run-ended" in events

    async def test_every_job_is_closed_at_the_stop(self, tmp_path: Path) -> None:
        first: List[str] = []
        second: List[str] = []
        jobs = [await self.a_job(tmp_path / "one", first), await self.a_job(tmp_path / "two", second)]
        application = FastAPI(lifespan=AppLifespan(jobs=jobs))
        async with application.router.lifespan_context(application):
            pass
        assert "close" in first
        assert "close" in second

    async def test_a_job_whose_initialise_fails_is_closed_and_fails_the_start(self, tmp_path: Path) -> None:
        events: List[str] = []
        job = await self.a_job(tmp_path, events, fail=True)
        application = FastAPI(lifespan=AppLifespan(jobs=[job]))
        with pytest.raises(RuntimeError):
            async with application.router.lifespan_context(application):
                events.append("served")
        assert "served" not in events
        assert "close" in events
