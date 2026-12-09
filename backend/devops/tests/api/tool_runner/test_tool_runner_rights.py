from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional

import pytest
from pydantic import JsonValue

from erp_models.outputs.assistant_tool_outcome.enums import ToolOutcomeStatus
from tests.api.tool_runner.helpers import ToolHarness


class TestRights:
    VOTE: str = "request-vote-cast"
    BODY: Dict[str, JsonValue] = {"body": {"request_id": 41}}

    async def declined(self, tmp_path: Path) -> ToolHarness:
        harness = ToolHarness(tmp_path)
        await harness.decline(41)
        return harness

    async def test_an_unknown_tool_is_refused_with_no_http_status(self, tmp_path: Path) -> None:
        harness = await self.declined(tmp_path)
        outcome = await harness.call("no-such-tool", "owner", {"body": {"request_id": 41}}, confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    async def test_a_missing_role_is_refused_and_nothing_is_counted(self, tmp_path: Path) -> None:
        harness = await self.declined(tmp_path)
        outcome = await harness.call(self.VOTE, None, self.BODY, company="Voter Co", confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger"])
    async def test_a_role_outside_the_roles_of_the_tool_is_refused_and_nothing_is_counted(
        self, tmp_path: Path, role: str
    ) -> None:
        harness = await self.declined(tmp_path)
        outcome = await harness.call(self.VOTE, role, self.BODY, company="Voter Co", confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    @pytest.mark.parametrize("confirmed", [False, None])
    async def test_a_write_tool_without_confirmation_asks_for_it_and_changes_nothing(
        self, tmp_path: Path, confirmed: Optional[bool]
    ) -> None:
        harness = await self.declined(tmp_path)
        arguments: Dict[str, JsonValue] = dict(self.BODY)
        if confirmed is not None:
            arguments["confirmed"] = confirmed
        outcome = await harness.call(self.VOTE, "owner", arguments, company="Voter Co")
        assert outcome.status is ToolOutcomeStatus.CONFIRMATION_NEEDED
        assert outcome.http_status is None
        assert outcome.message.strip()
        assert await harness.votes(41) == [0]

    async def test_a_factory_offer_without_confirmation_writes_no_notice(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        await harness.open_request(41)
        outcome = await harness.call("request-factory-offer", "maintainer", {"request_id": 41}, company=None)
        assert outcome.status is ToolOutcomeStatus.CONFIRMATION_NEEDED
        assert "factory-offer" not in await harness.notice_kinds()

    async def test_an_unknown_argument_is_invalid_and_changes_nothing(self, tmp_path: Path) -> None:
        harness = await self.declined(tmp_path)
        arguments: Dict[str, JsonValue] = {**self.BODY, "colour": "red"}
        outcome = await harness.call(self.VOTE, "owner", arguments, company="Voter Co", confirmed=True)
        assert outcome.status is ToolOutcomeStatus.INVALID
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    async def test_a_missing_path_parameter_is_invalid(self, tmp_path: Path) -> None:
        harness = ToolHarness(tmp_path)
        outcome = await harness.call("request-status-get", "owner", {})
        assert outcome.status is ToolOutcomeStatus.INVALID
        assert outcome.http_status is None
