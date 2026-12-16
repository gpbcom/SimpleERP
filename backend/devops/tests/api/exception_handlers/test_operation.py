from __future__ import annotations

import logging
from pathlib import Path
from typing import ClassVar

import httpx
import pytest
from fastapi import FastAPI

from erp_devops.api.exception_handlers.operation import OperationProblemHandler
from erp_devops.api.exception_handlers.problem import ProblemHandler
from erp_devops.api.exception_handlers.read import ReadProblemHandler
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestOperationProblemHandler:
    """The tests of the handler that adds the 405 answer of an unsupported operation to the read handler's."""

    CATALOG: ClassVar[Path] = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "error-codes.yaml"
    CANARY: ClassVar[str] = "canary-4b7e-do-not-print"

    def application(self) -> FastAPI:
        """Build an application with the handler registered and one unsupported route.

        Returns:
            The application to call.
        """
        application = FastAPI()
        OperationProblemHandler(self.CATALOG).register(application)
        application.add_api_route("/unsupported", self.unsupported, methods=["GET"])
        return application

    def client(self) -> httpx.AsyncClient:
        """Build an httpx client on the application.

        Returns:
            The client, to use as an async context manager.
        """
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=self.application()), base_url="http://probe")

    def test_it_keeps_every_answer_of_the_read_handler_and_adds_the_405(self) -> None:
        """Check that every answer of the read handler is kept and the 405 is added."""
        answers = OperationProblemHandler.ANSWERS
        assert answers[SEOperationNotSupportedError] == (ProblemHandler.REQUEST_CODE, 405)
        for error_type, answer in ReadProblemHandler.ANSWERS.items():
            assert answers[error_type] == answer

    async def unsupported(self) -> None:
        """Refuse the operation with the canary as the message of the error.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise SEOperationNotSupportedError(self.CANARY)

    async def test_an_unsupported_operation_is_answered_405_in_problem_json(self) -> None:
        """Check that an unsupported operation is answered 405 in problem JSON with the request code."""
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
        """Check that the message of the error reaches neither the body nor the logs.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.
        """
        caplog.set_level(logging.DEBUG)
        async with self.client() as client:
            reply = await client.get("/unsupported")
        assert self.CANARY not in reply.text
        assert self.CANARY not in caplog.text
