from __future__ import annotations

import logging
from typing import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from starlette.requests import Request

from erp_context.api.operation_not_supported_handlers.operation_not_supported_handler import (
    OperationNotSupportedHandler,
)
from erp_context.api.problems.problem import ProblemResponse
from erp_context.service.company_contexts.company_context import CompanyContextService
from erp_context.storage.request_contexts.request_context import RequestContextStore
from erp_models.context.request_contexts.request_context import RequestContext
from erp_models.context.user_contexts.user_context import UserContext
from erp_models.errors.error_catalogs.error_catalog import ErrorCatalog
from erp_models.errors.error_catalogs.exceptions import SEErrorCatalogUnknownCode
from erp_models.errors.error_code_entries.error_code_entry import ErrorCodeEntry
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_ids.company_id import CompanyId

REQUEST_ID = "req-405-a1"
SECRET_TEXT = "Bearer secret-token-405"


class TestOperationNotSupportedHandler:
    def refuse(self) -> None:
        raise SEOperationNotSupportedError(f"{SECRET_TEXT} was refused.")

    @pytest.fixture
    def catalog(self) -> ErrorCatalog:
        entry = ErrorCodeEntry(
            title="errors.operation_not_supported.title",
            why="errors.operation_not_supported.why",
            action="errors.operation_not_supported.action",
            reference="OPERATION-NOT-SUPPORTED-01",
        )
        return ErrorCatalog(codes={SEOperationNotSupportedError.CODE: entry})

    @pytest.fixture
    def context(self) -> CompanyContextService:
        return CompanyContextService(RequestContextStore())

    @pytest.fixture
    def handler(self, catalog: ErrorCatalog, context: CompanyContextService) -> OperationNotSupportedHandler:
        return OperationNotSupportedHandler(catalog, context)

    @pytest.fixture
    def bound(self, context: CompanyContextService) -> Iterator[str]:
        user = UserContext(user_id="user-405", company_id=CompanyId(value="company-405"))
        token = context.bind(RequestContext(user=user, request_id=REQUEST_ID))
        yield REQUEST_ID
        context.release(token)

    @pytest.fixture
    def request_(self) -> Request:
        return Request({"type": "http", "method": "POST", "path": "/records", "headers": []})

    async def test_the_response_is_405_problem_json(
        self, handler: OperationNotSupportedHandler, request_: Request
    ) -> None:
        response = await handler(request_, SEOperationNotSupportedError("Not supported."))
        assert isinstance(response, ProblemResponse)
        assert response.status_code == 405
        assert response.media_type == "application/problem+json"

    async def test_the_body_is_filled_from_the_catalogue_entry(
        self, handler: OperationNotSupportedHandler, catalog: ErrorCatalog, request_: Request
    ) -> None:
        entry = catalog.resolve(SEOperationNotSupportedError.CODE)
        response = await handler(request_, SEOperationNotSupportedError("Not supported."))
        body = response.body.decode("utf-8").replace(" ", "")
        assert '"status":405' in body
        for value in (SEOperationNotSupportedError.CODE, entry.title, entry.why, entry.action, entry.reference):
            assert f'"{value}"' in body

    async def test_the_instance_is_the_request_id_when_a_context_is_bound(
        self, handler: OperationNotSupportedHandler, request_: Request, bound: str
    ) -> None:
        response = await handler(request_, SEOperationNotSupportedError("Not supported."))
        assert f'"instance":"{bound}"' in response.body.decode("utf-8").replace(" ", "")

    async def test_there_is_no_instance_when_no_context_is_bound(
        self, handler: OperationNotSupportedHandler, request_: Request
    ) -> None:
        response = await handler(request_, SEOperationNotSupportedError("Not supported."))
        assert "instance" not in response.body.decode("utf-8")

    async def test_the_error_message_never_reaches_the_body(
        self, handler: OperationNotSupportedHandler, request_: Request
    ) -> None:
        response = await handler(request_, SEOperationNotSupportedError(f"{SECRET_TEXT} was refused."))
        assert "secret-token" not in response.body.decode("utf-8")

    async def test_an_answer_is_logged_at_info(
        self, handler: OperationNotSupportedHandler, request_: Request, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            await handler(request_, SEOperationNotSupportedError("Not supported."))
        records = [record for record in caplog.records if record.levelno == logging.INFO]
        assert records
        assert SEOperationNotSupportedError.CODE in records[0].getMessage()

    async def test_a_code_missing_from_the_catalogue_raises_after_an_error_log(
        self, context: CompanyContextService, request_: Request, caplog: pytest.LogCaptureFixture
    ) -> None:
        other = ErrorCodeEntry(
            title="errors.other.title", why="errors.other.why", action="errors.other.action", reference="OTHER-01"
        )
        handler = OperationNotSupportedHandler(ErrorCatalog(codes={"OTHER-01": other}), context)
        with caplog.at_level(logging.DEBUG), pytest.raises(SEErrorCatalogUnknownCode):
            await handler(request_, SEOperationNotSupportedError("Not supported."))
        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_route_that_raises_it_answers_405_problem_json(self, handler: OperationNotSupportedHandler) -> None:
        app = FastAPI()
        app.add_exception_handler(SEOperationNotSupportedError, handler)
        app.add_api_route("/records", self.refuse, methods=["POST"])
        response = TestClient(app).post("/records")
        assert response.status_code == 405
        assert response.headers["content-type"].startswith("application/problem+json")
        assert response.json()["code"] == SEOperationNotSupportedError.CODE
        assert "secret-token" not in response.text
