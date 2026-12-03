from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner


class TestEndpointLogs:
    def test_every_endpoint_of_the_repository_logs_at_info(self) -> None:
        assert EndpointLogScanner(ROOT).breaches() == []
