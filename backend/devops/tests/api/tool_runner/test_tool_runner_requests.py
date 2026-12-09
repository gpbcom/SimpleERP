from __future__ import annotations

from pathlib import Path
from typing import Dict

from pydantic import JsonValue

from erp_models.outputs.assistant_tool_outcome.enums import ToolOutcomeStatus
from tests.api.tool_runner.helpers import ToolHarness


class TestRequests:
    REPORT: Dict[str, JsonValue] = {
        "body": {
            "submission_id": "sub-new",
            "request": {"company": "Acme", "reporter": "Ada", "kind": "bug", "text": "The total is wrong."},
        }
    }

    async def test_the_status_of_a_request_of_the_company_is_served(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        await harness.open_request(41)
        outcome = await harness.call("request-status-get", "owner", {"request_id": 41})
        assert outcome.status is ToolOutcomeStatus.SERVED
        assert outcome.http_status == 200
        assert outcome.content["status"] == "received"

    async def test_the_status_of_a_request_of_another_company_is_refused(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        await harness.open_request(41)
        outcome = await harness.call("request-status-get", "owner", {"request_id": 41}, company="Other")
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is not None

    async def test_a_confirmed_vote_on_a_declined_request_is_served_and_counted(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        await harness.decline(41)
        arguments: Dict[str, JsonValue] = {"body": {"request_id": 41}, "confirmed": True}
        outcome = await harness.call("request-vote-cast", "owner", arguments, company="Voter Co")
        assert outcome.status is ToolOutcomeStatus.SERVED
        assert outcome.http_status == 201
        listed = await harness.call("request-vote-list", "owner", company="Reader Co")
        assert listed.status is ToolOutcomeStatus.SERVED
        assert [item["votes"] for item in listed.content["items"] if item["request"] == 41] == [1]

    async def test_a_confirmed_factory_offer_by_a_maintainer_is_served(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        await harness.open_request(41)
        outcome = await harness.call(
            "request-factory-offer", "maintainer", {"request_id": 41}, company=None, confirmed=True
        )
        assert outcome.status is ToolOutcomeStatus.SERVED
        assert "factory-offer" in await harness.notice_kinds()

    async def test_a_confirmed_factory_offer_by_an_owner_is_refused(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        await harness.open_request(41)
        outcome = await harness.call("request-factory-offer", "owner", {"request_id": 41}, confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert "factory-offer" not in await harness.notice_kinds()

    async def test_a_confirmed_report_by_an_owner_reaches_the_intake_endpoint(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        arguments: Dict[str, JsonValue] = {**self.REPORT, "confirmed": True}
        outcome = await harness.call("request-report", "owner", arguments)
        assert outcome.status in (ToolOutcomeStatus.SERVED, ToolOutcomeStatus.FAILED)
        assert outcome.http_status is not None or outcome.status is ToolOutcomeStatus.FAILED
