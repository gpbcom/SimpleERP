from __future__ import annotations

from typing import Callable, Dict, List

from pydantic import JsonValue

from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.middlewares.context.helpers import build_real, call


class TestRequestContextTrace:
    """The tests of the request context carried by the log lines of a real request.

    Attributes:
        COMPANY (str): The company sent with the call.
        REQUEST (str): The request id sent with the call.
        SERVICE_LOGGER (str): The end of the logger name of the service layer.
        REPOSITORY_LOGGER (str): The end of the logger name of the storage layer.
    """

    COMPANY = "C-trace-77"
    REQUEST = "trace-0001"
    SERVICE_LOGGER = "service.agent.devops_agent"
    REPOSITORY_LOGGER = "storage.agent.devops_agent"

    def starts(self, lines: List[Dict[str, JsonValue]]) -> List[Dict[str, JsonValue]]:
        """Select the lines that start an operation.

        Args:
            lines (List[Dict[str, JsonValue]]): The JSON log lines.

        Returns:
            The lines of a request whose message starts with ``Start``, never those of the lifespan.
        """
        return [line for line in lines if str(line["message"]).startswith("Start") and line["request"] != "-"]

    async def traced(
        self, config: DevOpsConfig, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> List[Dict[str, JsonValue]]:
        """Call the list of agent runs with a request id and a company, and read the lines it wrote.

        Args:
            config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.

        Returns:
            The JSON log lines written during the call.
        """
        response = await call(
            build_real(config),
            "/v1/agent-runs?request=1",
            {"X-Request-ID": self.REQUEST, "X-SimpleERP-Company": self.COMPANY},
        )
        assert response.status_code == 200
        assert response.headers["X-Request-ID"] == self.REQUEST
        return written()

    async def test_the_response_carries_the_request_id_sent(self, devops_config: DevOpsConfig) -> None:
        """Check that the response of the real application carries the request id sent.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
        """
        response = await call(build_real(devops_config), "/v1/agent-runs?request=1", {"X-Request-ID": self.REQUEST})
        assert response.headers["X-Request-ID"] == self.REQUEST

    async def test_the_start_lines_of_the_three_layers_carry_the_same_request_feature_and_endpoint(
        self, devops_config: DevOpsConfig, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        """Check that the ``Start`` lines of the three layers share one request, feature and endpoint.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.
        """
        starts = self.starts(await self.traced(devops_config, written))
        loggers = [str(line["logger"]) for line in starts]
        assert any(name.endswith(self.SERVICE_LOGGER) for name in loggers)
        assert any(name.endswith(self.REPOSITORY_LOGGER) for name in loggers)
        assert any(not name.endswith((self.SERVICE_LOGGER, self.REPOSITORY_LOGGER)) for name in loggers)
        assert {(line["request"], line["feature"], line["endpoint"]) for line in starts} == {
            (self.REQUEST, "agent-runs", "list_runs")
        }

    async def test_every_line_of_the_request_carries_the_service_and_the_request(
        self, devops_config: DevOpsConfig, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        """Check that every line carries the service ``devops`` and that the lines of the call carry its request id.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.
        """
        lines = await self.traced(devops_config, written)
        inside = [line for line in lines if line["request"] != "-"]
        assert inside
        assert {line["service"] for line in lines} == {"devops"}
        assert {line["request"] for line in inside} == {self.REQUEST}

    async def test_the_company_is_in_the_company_tag_and_in_no_message(
        self, devops_config: DevOpsConfig, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        """Check that the ``Start`` lines carry the company in their company tag and that no message holds it.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.
        """
        lines = await self.traced(devops_config, written)
        assert {line["company"] for line in self.starts(lines)} == {self.COMPANY}
        assert all(self.COMPANY not in str(line["message"]) for line in lines)

    async def test_every_line_holds_the_nine_fields_in_order(
        self, devops_config: DevOpsConfig, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        """Check that every line starts with the nine fields of the log format, in order.

        Args:
            devops_config (DevOpsConfig): The configuration of the test service.
            written (Callable[[], List[Dict[str, JsonValue]]]): The reader of the JSON lines the service wrote.
        """
        lines = await self.traced(devops_config, written)
        fields = ["time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint"]
        assert lines
        assert all(list(line)[:9] == fields for line in lines)
