from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Optional

import httpx
from fastapi import FastAPI
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_devops.api.tool_runner.tool_runner import ToolRunner
from erp_models.catalogs.assistant.tool.catalog import AssistantToolCatalog
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.ids.company_id import CompanyId
from erp_models.outputs.assistant.tool_outcome import AssistantToolOutcome
from erp_models.schema.requests.assistant.tool_call import AssistantToolCall
from tests.api.v1.request.status.seeder import RequestStatusSeeder
from tests.api.v1.ticket_filing import TicketFiling


class ToolHarness:
    """Run the tool runner against a DevOps application built in memory, and read its answers back.

    Attributes:
        CATALOG_PATH (Path): The assistant tool catalogue of the service.
        BASE_URL (str): The host name the in-memory client sends its requests to.
        MOMENT (str): The time every GitHub event of the tests occurs at.
        MAINTAINER (Dict[str, str]): The headers of a request sent as a maintainer.
        application (FastAPI): The DevOps application.
        catalog (AssistantToolCatalog): The loaded tool catalogue.
        runner (ToolRunner): The tool runner under test.
        seeder (RequestStatusSeeder): The seeder of the submissions the requests come from.
    """

    CATALOG_PATH: ClassVar[Path] = Path(__file__).resolve().parents[3] / "conf" / "catalogs" / "assistant-tools.yaml"
    BASE_URL: ClassVar[str] = "http://devops"
    MOMENT: ClassVar[str] = "2026-12-01T10:00:00+00:00"
    MAINTAINER: ClassVar[Dict[str, str]] = {"X-SimpleERP-Role": "maintainer"}

    def __init__(self, config: DevOpsConfig, tickets: TicketFiling) -> None:
        """Build the application, load the catalogue and create the runner and the seeder.

        Args:
            config (DevOpsConfig): The configuration of the DevOps service.
            tickets (TicketFiling): The fake filing of tickets the application files into.
        """
        self.application: FastAPI = AppFactory(config).build()
        self.catalog = AssistantToolCatalog.load(self.CATALOG_PATH)
        self.runner = ToolRunner(self.application, self.catalog)
        self.seeder = RequestStatusSeeder(tickets)

    def headers(self, role: str, company: Optional[str] = None) -> Dict[str, str]:
        """Build the headers that identify the caller of a request.

        Args:
            role (str): The role of the caller.
            company (Optional[str]): The company of the caller, left out of the headers when ``None``.

        Returns:
            Dict[str, str]: The headers.
        """
        headers = {"X-SimpleERP-Role": role}
        if company is not None:
            headers["X-SimpleERP-Company"] = company
        return headers

    async def seed(self, submission_id: str, ticket: int, company: str = "Acme") -> None:
        """Seed one submission that is filed as one ticket.

        Args:
            submission_id (str): The identifier of the submission.
            ticket (int): The number of the ticket it is filed as.
            company (str): The company that made the submission.
        """
        await self.seeder(submission_id, ticket, company)

    async def send(
        self, method: str, path: str, headers: Dict[str, str], payload: Optional[Dict[str, JsonValue]] = None
    ) -> httpx.Response:
        """Send one HTTP request to the application through its ASGI transport.

        Args:
            method (str): The HTTP method.
            path (str): The path of the request.
            headers (Dict[str, str]): The headers of the request.
            payload (Optional[Dict[str, JsonValue]]): The JSON body, if any.

        Returns:
            httpx.Response: The response of the application.
        """
        transport = httpx.ASGITransport(app=self.application)
        async with httpx.AsyncClient(transport=transport, base_url=self.BASE_URL) as client:
            return await client.request(method, path, headers=headers, json=payload)

    async def event(self, action: str, request: int, **fields: JsonValue) -> None:
        """Send one GitHub event on a request as a maintainer and check that it is accepted.

        Args:
            action (str): The action of the event.
            request (int): The number of the request the event is about.
            **fields (JsonValue): The other fields of the event.
        """
        payload: Dict[str, JsonValue] = {"action": action, "request": request, "occurred_at": self.MOMENT, **fields}
        response = await self.send("POST", "/v1/request-statuses/github-events", self.MAINTAINER, payload)
        assert response.status_code == 200

    async def open_request(self, ticket: int, company: str = "Acme") -> None:
        """Seed a submission and open its request with an ``opened`` event.

        Args:
            ticket (int): The number of the request.
            company (str): The company that owns the request.
        """
        await self.seed(f"sub-{ticket}", ticket, company)
        await self.event("opened", ticket)

    async def decline(self, ticket: int, company: str = "Acme") -> None:
        """Open a request, then close it as not planned so that it is declined.

        Args:
            ticket (int): The number of the request.
            company (str): The company that owns the request.
        """
        await self.open_request(ticket, company)
        await self.event("closed", ticket, state_reason="not_planned", reason="Too specific")

    async def votes(self, ticket: int) -> List[int]:
        """Read the vote counts that the public list gives for one request.

        Args:
            ticket (int): The number of the request.

        Returns:
            List[int]: The vote count of each item of the list that is about the request.
        """
        response = await self.send("GET", "/v1/request-votes/public", self.headers("owner", "Reader Co"))
        return [item["votes"] for item in response.json()["items"] if item["request"] == ticket]

    async def notice_kinds(self, company: str = "Acme") -> List[str]:
        """Read the kinds of the notices of one company.

        Args:
            company (str): The company whose notices are read.

        Returns:
            List[str]: The kind of each notice.
        """
        response = await self.send("GET", "/v1/request-statuses/notices", self.headers("owner", company))
        return [item["kind"] for item in response.json()["items"]]

    async def status_of(self, ticket: int, company: str = "Acme") -> str:
        """Read the status of one request of one company.

        Args:
            ticket (int): The number of the request.
            company (str): The company that owns the request.

        Returns:
            str: The status of the request.
        """
        response = await self.send("GET", f"/v1/request-statuses/{ticket}", self.headers("owner", company))
        return str(response.json()["status"])

    async def call(
        self,
        tool: str,
        role: Optional[str],
        arguments: Optional[Dict[str, JsonValue]] = None,
        company: Optional[str] = "Acme",
        confirmed: bool = False,
    ) -> AssistantToolOutcome:
        """Invoke one tool through the runner.

        Args:
            tool (str): The name of the tool.
            role (Optional[str]): The role of the caller.
            arguments (Optional[Dict[str, JsonValue]]): The arguments of the call, none by default.
            company (Optional[str]): The company of the caller.
            confirmed (bool): Whether the caller confirmed the call.

        Returns:
            AssistantToolOutcome: The outcome the runner gives.
        """
        call = AssistantToolCall(
            tool=tool,
            arguments=arguments or {},
            role=role,
            company=CompanyId(value=company) if company is not None else None,
            confirmed=confirmed,
        )
        return await self.runner.invoke(call)
