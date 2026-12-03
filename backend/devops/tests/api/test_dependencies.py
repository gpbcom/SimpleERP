from __future__ import annotations

from typing import Callable

import pytest
from fastapi import FastAPI, Request
from pydantic import JsonValue

from erp_devops.api.app_factory import AppFactory
from erp_devops.api.dependencies import (
    get_agent_rights_service,
    get_agent_run_service,
    get_audit_service,
    get_health_service,
    get_logger,
    get_request_service,
    get_ticket_draft_service,
    get_user_feature_service,
    get_user_ticket_service,
)
from erp_devops.models.devops_configs.devops_config import DevopsConfig


class TestDependencies:
    def a_request(self, application: FastAPI) -> Request:
        return Request({"type": "http", "app": application, "headers": []})

    @pytest.mark.parametrize(
        ("provider", "name"),
        [
            (get_logger, "logger"),
            (get_health_service, "health_service"),
            (get_request_service, "request_service"),
            (get_user_ticket_service, "user_ticket_service"),
            (get_user_feature_service, "user_feature_service"),
            (get_ticket_draft_service, "ticket_draft_service"),
            (get_agent_run_service, "agent_run_service"),
            (get_agent_rights_service, "agent_rights_service"),
            (get_audit_service, "audit_service"),
        ],
    )
    def test_each_provider_hands_out_what_the_factory_stored(
        self, provider: Callable[[Request], JsonValue], name: str
    ) -> None:
        application = AppFactory(DevopsConfig()).build()
        assert provider(self.a_request(application)) is getattr(application.state, name)

    def test_two_requests_of_one_application_share_the_same_service(self) -> None:
        application = AppFactory(DevopsConfig()).build()
        assert get_request_service(self.a_request(application)) is get_request_service(self.a_request(application))
