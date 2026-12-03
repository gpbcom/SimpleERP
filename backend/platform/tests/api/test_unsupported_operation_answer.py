from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, Set

import httpx

from erp_models.configuration.platform_configs.platform_config import PlatformConfig
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.api.app_factory import AppFactory
from erp_platform.service.health.health import HealthService


class TestUnsupportedOperationAnswer:
    ERROR_CODES_PATH: ClassVar[Path] = Path(__file__).resolve().parents[2] / "conf" / "catalogs" / "error_codes.yaml"
    COMPANY_HEADERS: ClassVar[Dict[str, str]] = {"X-Company-Id": "C-12", "X-User-Id": "U-7"}
    BODY_MEMBERS: ClassVar[Set[str]] = {"type", "title", "status", "detail", "code", "action", "reference", "instance"}

    async def unsupported(self) -> None:
        await HealthService().delete(None)

    async def answer(self) -> httpx.Response:
        app = AppFactory(PlatformConfig(error_codes_path=str(self.ERROR_CODES_PATH))).build()
        app.add_api_route("/v1/unsupported", self.unsupported, methods=["GET"])
        transport = httpx.ASGITransport(app=app, raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url="http://platform") as client:
            return await client.get("/v1/unsupported", headers=self.COMPANY_HEADERS)

    async def test_an_unsupported_operation_answers_405_as_problem_json(self) -> None:
        response = await self.answer()
        assert response.status_code == 405
        assert response.headers["content-type"].startswith("application/problem+json")

    async def test_the_problem_carries_the_error_code(self) -> None:
        response = await self.answer()
        assert response.json()["code"] == SEOperationNotSupportedError.CODE == "OPERATION-NOT-SUPPORTED-01"

    async def test_the_body_holds_only_problem_members(self) -> None:
        response = await self.answer()
        assert set(response.json()) <= self.BODY_MEMBERS

    async def test_the_error_message_is_not_in_the_body(self) -> None:
        response = await self.answer()
        assert "Not offered by" not in response.text
