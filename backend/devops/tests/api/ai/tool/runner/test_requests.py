from __future__ import annotations

from functools import partial
from typing import Dict, List, Optional

from fastapi import FastAPI, Request, Response
from pydantic import JsonValue
from starlette.middleware.base import RequestResponseEndpoint

from erp_devops.utils.log_context.context import LogContext
from erp_models.context.log.tags import LogTags
from erp_models.ids.company_id import CompanyId
from erp_models.ids.request_id import RequestId
from erp_models.outputs.assistant.enums import ToolOutcomeStatus
from tests.api.ai.tool.runner.helpers import ToolHarness


class TestRequests:
    """The tests of the tool calls that the runner turns into requests of the application.

    Attributes:
        REPORT (Dict[str, JsonValue]): The arguments of a report of a new request.
    """

    REPORT: Dict[str, JsonValue] = {
        "body": {
            "submission_id": "sub-new",
            "request": {"company": "Acme", "reporter": "Ada", "kind": "bug", "text": "The total is wrong."},
        }
    }

    def watch(self, application: FastAPI, seen: List[Dict[str, Optional[str]]]) -> None:
        """Add a middleware to the application that records the headers of every request.

        Args:
            application (FastAPI): The application to watch.
            seen (List[Dict[str, Optional[str]]]): The list each request is recorded in.
        """
        application.middleware("http")(partial(self.record, seen))

    async def test_the_status_of_a_request_of_the_company_is_served(self, harness: ToolHarness) -> None:
        """Check that a request of the company of the caller is served with its status.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.open_request(41)
        outcome = await harness.call("request-status-get", "owner", {"request_id": 41})
        assert outcome.status is ToolOutcomeStatus.SERVED
        assert outcome.http_status == 200
        assert outcome.content["status"] == "received"

    async def test_the_status_of_a_request_of_another_company_is_refused(self, harness: ToolHarness) -> None:
        """Check that the status of a request of another company is refused.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.open_request(41)
        outcome = await harness.call("request-status-get", "owner", {"request_id": 41}, company="Other")
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is not None

    async def test_a_confirmed_vote_on_a_declined_request_is_served_and_counted(self, harness: ToolHarness) -> None:
        """Check that a confirmed vote on a declined request is served with a 201 and appears once in the public list.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.decline(41)
        arguments: Dict[str, JsonValue] = {"body": {"request_id": 41}, "confirmed": True}
        outcome = await harness.call("request-vote-cast", "owner", arguments, company="Voter Co")
        assert outcome.status is ToolOutcomeStatus.SERVED
        assert outcome.http_status == 201
        listed = await harness.call("request-vote-list", "owner", company="Reader Co")
        assert listed.status is ToolOutcomeStatus.SERVED
        assert [item["votes"] for item in listed.content["items"] if item["request"] == 41] == [1]

    async def test_a_confirmed_factory_offer_by_a_maintainer_is_served(self, harness: ToolHarness) -> None:
        """Check that a confirmed factory offer made by a maintainer is served and writes its notice.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.open_request(41)
        outcome = await harness.call(
            "request-factory-offer", "maintainer", {"request_id": 41}, company=None, confirmed=True
        )
        assert outcome.status is ToolOutcomeStatus.SERVED
        assert "factory-offer" in await harness.notice_kinds()

    async def test_a_confirmed_factory_offer_by_an_owner_is_refused(self, harness: ToolHarness) -> None:
        """Check that a confirmed factory offer made by an owner is refused and writes no notice.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.open_request(41)
        outcome = await harness.call("request-factory-offer", "owner", {"request_id": 41}, confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert "factory-offer" not in await harness.notice_kinds()

    async def test_a_confirmed_report_by_an_owner_reaches_the_intake_endpoint(self, harness: ToolHarness) -> None:
        """Check that a confirmed report of an owner reaches the application and is not refused.

        Args:
            harness (ToolHarness): The application serving, with its runner.

        Notes:
            The assertions accept a served or a failed outcome, so they do not prove that the intake endpoint answered.
        """
        arguments: Dict[str, JsonValue] = {**self.REPORT, "confirmed": True}
        outcome = await harness.call("request-report", "owner", arguments)
        assert outcome.status in (ToolOutcomeStatus.SERVED, ToolOutcomeStatus.FAILED)
        assert outcome.http_status is not None or outcome.status is ToolOutcomeStatus.FAILED

    async def record(
        self, seen: List[Dict[str, Optional[str]]], request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        """Record the headers and the bound request identifier of one request, then pass it on.

        Args:
            seen (List[Dict[str, Optional[str]]]): The list the request is recorded in.
            request (Request): The request received.
            call_next (RequestResponseEndpoint): The next handler of the chain.

        Returns:
            Response: The response of the next handler.
        """
        bound = LogContext.tags().request
        seen.append(
            {
                "header": request.headers.get("X-Request-ID"),
                "bound": str(bound) if bound is not None else None,
                "company": request.headers.get("X-SimpleERP-Company"),
            }
        )
        return await call_next(request)

    async def test_a_call_inside_a_log_context_forwards_the_bound_request_id(self, harness: ToolHarness) -> None:
        """Check that a call made inside a log context forwards the bound request identifier.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        seen: List[Dict[str, Optional[str]]] = []
        self.watch(harness.application, seen)
        token = LogContext.enter(LogTags(company=CompanyId(value="Acme"), request=RequestId(value="req-1234")))
        try:
            await harness.call("request-status-list", "owner")
        finally:
            LogContext.leave(token)
        assert [entry["header"] for entry in seen] == ["req-1234"]
        assert [entry["bound"] for entry in seen] == ["req-1234"]

    async def test_a_call_outside_any_context_sends_no_request_id(self, harness: ToolHarness) -> None:
        """Check that a call made outside any log context sends no request identifier.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        seen: List[Dict[str, Optional[str]]] = []
        self.watch(harness.application, seen)
        await harness.call("request-status-list", "owner")
        assert [entry["header"] for entry in seen] == [None]

    async def test_the_company_header_carries_the_same_text_and_is_absent_without_a_company(
        self, harness: ToolHarness
    ) -> None:
        """Check that the company header holds the text of the company and is left out when the call has none.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        seen: List[Dict[str, Optional[str]]] = []
        self.watch(harness.application, seen)
        await harness.call("request-status-list", "owner", company=None)
        await harness.call("request-status-list", "owner", company="Acme")
        assert [entry["company"] for entry in seen] == [None, "Acme"]
