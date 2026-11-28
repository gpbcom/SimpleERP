from __future__ import annotations

import logging

import pytest
from fastapi import FastAPI

from erp_devops.api.http.app_lifespan import AppLifespan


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
        application = FastAPI(lifespan=AppLifespan(own))
        async with application.router.lifespan_context(application):
            pass
        assert {r.name for r in caplog.records if r.levelno == logging.INFO} == {own.name}
