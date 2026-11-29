from __future__ import annotations

from typing import Callable

import pytest
from fastapi import FastAPI, Request

from erp_devops.api.app_factory import AppFactory
from erp_devops.api.dependencies import (
    get_health_service,
    get_intake_service,
    get_issue_reader,
    get_logger,
    get_request_reader,
)
from erp_devops.models.config.devops_config import DevopsConfig


class TestDependencies:
    def a_request(self, application: FastAPI) -> Request:
        return Request({"type": "http", "app": application, "headers": []})

    @pytest.mark.parametrize(
        ("provider", "name"),
        [
            (get_logger, "logger"),
            (get_health_service, "health_service"),
            (get_intake_service, "intake_service"),
            (get_request_reader, "request_reader"),
            (get_issue_reader, "issue_reader"),
        ],
    )
    def test_each_provider_hands_out_what_the_factory_stored(
        self, provider: Callable[[Request], object], name: str
    ) -> None:
        application = AppFactory(DevopsConfig()).build()
        assert provider(self.a_request(application)) is getattr(application.state, name)

    def test_two_requests_of_one_application_share_the_same_service(self) -> None:
        application = AppFactory(DevopsConfig()).build()
        assert get_request_reader(self.a_request(application)) is get_request_reader(self.a_request(application))
