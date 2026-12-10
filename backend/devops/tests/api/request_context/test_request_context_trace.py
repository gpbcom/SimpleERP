from __future__ import annotations

from pathlib import Path
from typing import Callable, Dict, List

from pydantic import JsonValue

from tests.api.request_context.helpers import build_real, call


class TestRequestContextTrace:
    COMPANY = "C-trace-77"
    REQUEST = "trace-0001"
    SERVICE_LOGGER = "service.agent.devops_agent"
    REPOSITORY_LOGGER = "storage.agent.devops_agent"

    def starts(self, lines: List[Dict[str, JsonValue]]) -> List[Dict[str, JsonValue]]:
        return [line for line in lines if str(line["message"]).startswith("Start")]

    async def traced(
        self, folder: Path, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> List[Dict[str, JsonValue]]:
        response = await call(
            build_real(folder),
            "/v1/agent-runs?request=1",
            {"X-Request-ID": self.REQUEST, "X-SimpleERP-Company": self.COMPANY},
        )
        assert response.status_code == 200
        assert response.headers["X-Request-ID"] == self.REQUEST
        return written()

    async def test_the_response_carries_the_request_id_sent(self, tmp_path: Path) -> None:
        response = await call(build_real(tmp_path), "/v1/agent-runs?request=1", {"X-Request-ID": self.REQUEST})
        assert response.headers["X-Request-ID"] == self.REQUEST

    async def test_the_start_lines_of_the_three_layers_carry_the_same_request_feature_and_endpoint(
        self, tmp_path: Path, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        starts = self.starts(await self.traced(tmp_path, written))
        loggers = [str(line["logger"]) for line in starts]
        assert any(name.endswith(self.SERVICE_LOGGER) for name in loggers)
        assert any(name.endswith(self.REPOSITORY_LOGGER) for name in loggers)
        assert any(not name.endswith((self.SERVICE_LOGGER, self.REPOSITORY_LOGGER)) for name in loggers)
        assert {(line["request"], line["feature"], line["endpoint"]) for line in starts} == {
            (self.REQUEST, "agent-runs", "list_runs")
        }

    async def test_every_line_of_the_request_carries_the_service_and_the_request(
        self, tmp_path: Path, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        lines = await self.traced(tmp_path, written)
        inside = [line for line in lines if line["request"] != "-"]
        assert inside
        assert {line["service"] for line in lines} == {"devops"}
        assert {line["request"] for line in inside} == {self.REQUEST}

    async def test_the_company_is_in_the_company_tag_and_in_no_message(
        self, tmp_path: Path, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        lines = await self.traced(tmp_path, written)
        assert {line["company"] for line in self.starts(lines)} == {self.COMPANY}
        assert all(self.COMPANY not in str(line["message"]) for line in lines)

    async def test_every_line_holds_the_nine_fields_in_order(
        self, tmp_path: Path, written: Callable[[], List[Dict[str, JsonValue]]]
    ) -> None:
        lines = await self.traced(tmp_path, written)
        fields = ["time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint"]
        assert lines
        assert all(list(line)[:9] == fields for line in lines)
