from __future__ import annotations

import io
import json
import logging
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List

import httpx
import pytest
from fastapi import FastAPI

from erp_logging.filters.context_filter import ContextFilter
from erp_logging.formatters.json_lines_formatter import JsonLinesFormatter
from erp_models.configuration.platform.platform import PlatformConfig
from erp_platform.api.app import AppFactory


class TestRequestContextFailure:
    ERROR_CODES_PATH: ClassVar[Path] = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "error-codes.yaml"
    HEADERS: ClassVar[Dict[str, str]] = {"X-Company-Id": "C-12", "X-User-Id": "U-7", "X-Request-ID": "fail-0001"}

    def app(self) -> FastAPI:
        application = AppFactory(PlatformConfig(error_codes_path=str(self.ERROR_CODES_PATH))).build()
        application.add_api_route("/v1/boom", self.boom, tags=["health"], name="break-things")
        return application

    @pytest.fixture
    def lines(self) -> Iterator[io.StringIO]:
        stream = io.StringIO()
        handler = logging.StreamHandler(stream)
        handler.addFilter(ContextFilter("platform"))
        handler.setFormatter(JsonLinesFormatter())
        root = logging.getLogger()
        previous = root.level
        root.addHandler(handler)
        root.setLevel(logging.DEBUG)
        try:
            yield stream
        finally:
            root.removeHandler(handler)
            root.setLevel(previous)

    async def boom(self) -> Dict[str, str]:
        raise RuntimeError("secret-failure-text")

    async def get(self) -> httpx.Response:
        transport = httpx.ASGITransport(app=self.app(), raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url="http://platform") as client:
            return await client.get("/v1/boom", headers=self.HEADERS)

    async def test_an_unexpected_failure_answers_500_with_the_request_id_sent(self) -> None:
        response = await self.get()
        assert response.status_code == 500
        assert response.headers["X-Request-ID"] == "fail-0001"
        assert response.json()["code"] == "PLATFORM-INTERNAL-01"
        assert "secret-failure-text" not in response.text

    async def test_the_lines_written_while_answering_carry_the_request_feature_and_endpoint(
        self, lines: io.StringIO
    ) -> None:
        await self.get()
        parsed: List[Dict[str, str]] = [json.loads(line) for line in lines.getvalue().splitlines() if line.strip()]
        answering = [
            line
            for line in parsed
            if line["logger"].startswith("erp_platform") and "Unexpected failure" in line["message"]
        ]
        assert answering
        assert {(line["request"], line["feature"], line["endpoint"]) for line in answering} == {
            ("fail-0001", "health", "break-things")
        }
