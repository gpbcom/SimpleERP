from __future__ import annotations

from typing import Callable

import pytest
from fastapi import FastAPI, HTTPException, Request
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_devops.api.dependencies import (
    get_audit_service,
    get_company,
    get_copy_service,
    get_cost_service,
    get_devops_agent_service,
    get_health_service,
    get_logger,
    get_quality_service,
    get_request_service,
    get_user_feature_service,
    get_user_ticket_service,
    get_vulnerability_case_service,
)
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig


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
            (get_devops_agent_service, "devops_agent_service"),
            (get_audit_service, "audit_service"),
            (get_copy_service, "copy_service"),
            (get_cost_service, "cost_service"),
            (get_quality_service, "quality_service"),
            (get_vulnerability_case_service, "vulnerability_case_service"),
        ],
    )
    def test_each_provider_hands_out_what_the_factory_stored(
        self, provider: Callable[[Request], JsonValue], name: str
    ) -> None:
        application = AppFactory(DevOpsConfig()).build()
        assert provider(self.a_request(application)) is getattr(application.state, name)

    @pytest.mark.parametrize(
        ("provider", "name"),
        [
            (get_copy_service, "copy_service"),
            (get_cost_service, "cost_service"),
            (get_quality_service, "quality_service"),
            (get_vulnerability_case_service, "vulnerability_case_service"),
        ],
    )
    def test_a_new_provider_hands_out_the_service_of_a_bare_state(
        self, provider: Callable[[Request], JsonValue], name: str
    ) -> None:
        application = FastAPI()
        sentinel = object()
        setattr(application.state, name, sentinel)
        assert provider(self.a_request(application)) is sentinel

    @pytest.mark.parametrize("name", ["copy_service", "cost_service", "quality_service", "vulnerability_case_service"])
    def test_the_factory_stores_the_new_services_on_the_state(self, name: str) -> None:
        assert getattr(AppFactory(DevOpsConfig()).build().state, name) is not None

    def a_request_with_company(self, application: FastAPI, value: str) -> Request:
        headers = [(b"x-simpleerp-company", value.encode("utf-8"))]
        return Request({"type": "http", "app": application, "headers": headers})

    def test_the_company_is_read_and_stripped(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        assert get_company(self.a_request_with_company(application, "  acme ")) == "acme"

    def test_a_missing_company_is_refused(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        with pytest.raises(HTTPException) as caught:
            get_company(self.a_request(application))
        assert caught.value.status_code == 403
        assert caught.value.detail == "SECompanyMissing"

    def test_a_blank_company_is_refused(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        with pytest.raises(HTTPException) as caught:
            get_company(self.a_request_with_company(application, "   "))
        assert caught.value.status_code == 403

    def test_two_requests_of_one_application_share_the_same_service(self) -> None:
        application = AppFactory(DevOpsConfig()).build()
        assert get_request_service(self.a_request(application)) is get_request_service(self.a_request(application))
