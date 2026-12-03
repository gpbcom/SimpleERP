from __future__ import annotations

import logging
from pathlib import Path
from typing import ClassVar

import httpx
import pytest
from fastapi import FastAPI

from erp_devops.api.exception_handlers.operation_problem_handler import OperationProblemHandler
from erp_devops.api.exception_handlers.problem_handler import ProblemHandler
from erp_devops.api.exception_handlers.read_problem_handler import ReadProblemHandler
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError


class TestOperationProblemHandler:
    CATALOG: ClassVar[Path] = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "error_codes.yaml"
    CANARY: ClassVar[str] = "canary-4b7e-do-not-print"

    def application(self) -> FastAPI:
        application = FastAPI()
        OperationProblemHandler(self.CATALOG).register(application)
        application.add_api_route("/unsupported", self.unsupported, methods=["GET"])
        return application

    def client(self) -> httpx.AsyncClient:
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=self.application()), base_url="http://probe")

    def test_it_keeps_every_answer_of_the_read_handler_and_adds_the_405(self) -> None:
        answers = OperationProblemHandler.ANSWERS
        assert answers[SEOperationNotSupportedError] == (ProblemHandler.REQUEST_CODE, 405)
        for error_type, answer in ReadProblemHandler.ANSWERS.items():
            assert answers[error_type] == answer

    async def unsupported(self) -> None:
        raise SEOperationNotSupportedError(self.CANARY)

    async def test_an_unsupported_operation_is_answered_405_in_problem_json(self) -> None:
        async with self.client() as client:
            reply = await client.get("/unsupported")
        assert reply.status_code == 405
        assert reply.headers["content-type"].split(";")[0] == "application/problem+json"
        body = reply.json()
        assert body["code"] == "DEVOPS-REQUEST-01"
        assert body["status"] == 405

    async def test_the_message_of_the_error_reaches_neither_the_body_nor_the_logs(
        self, caplog: pytest.LogCaptureFixture
    ) -> None:
        caplog.set_level(logging.DEBUG)
        async with self.client() as client:
            reply = await client.get("/unsupported")
        assert self.CANARY not in reply.text
        assert self.CANARY not in caplog.text
