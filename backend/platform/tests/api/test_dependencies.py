from __future__ import annotations

from pathlib import Path

from starlette.requests import Request

from erp_models.configuration.platform_configs.platform_config import PlatformConfig
from erp_platform.api.app_factory import AppFactory
from erp_platform.api.dependencies import (
    get_contract_service,
    get_health_service,
    get_logger,
    get_problem_service,
)


class TestDependencies:
    ERROR_CODES_PATH = Path(__file__).resolve().parents[2] / "conf" / "catalogs" / "error_codes.yaml"

    def a_request(self) -> Request:
        app = AppFactory(PlatformConfig(error_codes_path=str(self.ERROR_CODES_PATH))).build()
        return Request({"type": "http", "app": app, "headers": []})

    def test_get_logger_returns_the_logger_of_the_state(self) -> None:
        request = self.a_request()
        assert get_logger(request) is request.app.state.logger

    def test_get_contract_service_returns_the_service_of_the_state(self) -> None:
        request = self.a_request()
        assert get_contract_service(request) is request.app.state.contract_service

    def test_get_health_service_returns_the_service_of_the_state(self) -> None:
        request = self.a_request()
        assert get_health_service(request) is request.app.state.health_service

    def test_get_problem_service_returns_the_service_of_the_state(self) -> None:
        request = self.a_request()
        assert get_problem_service(request) is request.app.state.problem_service
