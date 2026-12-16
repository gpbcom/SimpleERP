from __future__ import annotations

from typing import Dict, Optional

import pytest
from pydantic import JsonValue

from erp_models.outputs.assistant.enums import ToolOutcomeStatus
from tests.api.ai.tool.runner.helpers import ToolHarness


class TestRights:
    """The tests of the refusals of the tool runner, by role, by name, by confirmation and by argument.

    Attributes:
        VOTE (str): The name of the tool that casts a vote.
        BODY (Dict[str, JsonValue]): The arguments of a vote on request 41.
    """

    VOTE: str = "request-vote-cast"
    BODY: Dict[str, JsonValue] = {"body": {"request_id": 41}}

    async def test_an_unknown_tool_is_refused_with_no_http_status(self, harness: ToolHarness) -> None:
        """Check that a tool that is not in the catalogue is refused without any HTTP call and counts no vote.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.decline(41)
        outcome = await harness.call("no-such-tool", "owner", {"body": {"request_id": 41}}, confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    async def test_a_missing_role_is_refused_and_nothing_is_counted(self, harness: ToolHarness) -> None:
        """Check that a call without a role is refused without any HTTP call and counts no vote.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.decline(41)
        outcome = await harness.call(self.VOTE, None, self.BODY, company="Voter Co", confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    @pytest.mark.parametrize("role", ["maintainer", "hosting-engineer", "stranger"])
    async def test_a_role_outside_the_roles_of_the_tool_is_refused_and_nothing_is_counted(
        self, harness: ToolHarness, role: str
    ) -> None:
        """Check that a role the tool does not list is refused without any HTTP call and counts no vote.

        Args:
            harness (ToolHarness): The application serving, with its runner.
            role (str): The role of the caller.
        """
        await harness.decline(41)
        outcome = await harness.call(self.VOTE, role, self.BODY, company="Voter Co", confirmed=True)
        assert outcome.status is ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    @pytest.mark.parametrize("confirmed", [False, None])
    async def test_a_write_tool_without_confirmation_asks_for_it_and_changes_nothing(
        self, harness: ToolHarness, confirmed: Optional[bool]
    ) -> None:
        """Check that a write call that is not confirmed asks for its confirmation, with a message, and counts no vote.

        Args:
            harness (ToolHarness): The application serving, with its runner.
            confirmed (Optional[bool]): The confirmation sent, or ``None`` when the argument is left out.
        """
        await harness.decline(41)
        arguments: Dict[str, JsonValue] = dict(self.BODY)
        if confirmed is not None:
            arguments["confirmed"] = confirmed
        outcome = await harness.call(self.VOTE, "owner", arguments, company="Voter Co")
        assert outcome.status is ToolOutcomeStatus.CONFIRMATION_NEEDED
        assert outcome.http_status is None
        assert outcome.message.strip()
        assert await harness.votes(41) == [0]

    async def test_a_factory_offer_without_confirmation_writes_no_notice(self, harness: ToolHarness) -> None:
        """Check that a factory offer that is not confirmed asks for its confirmation and writes no notice.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.open_request(41)
        outcome = await harness.call("request-factory-offer", "maintainer", {"request_id": 41}, company=None)
        assert outcome.status is ToolOutcomeStatus.CONFIRMATION_NEEDED
        assert "factory-offer" not in await harness.notice_kinds()

    async def test_an_unknown_argument_is_invalid_and_changes_nothing(self, harness: ToolHarness) -> None:
        """Check that an undeclared argument makes the call invalid, with no HTTP call and no vote counted.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        await harness.decline(41)
        arguments: Dict[str, JsonValue] = {**self.BODY, "colour": "red"}
        outcome = await harness.call(self.VOTE, "owner", arguments, company="Voter Co", confirmed=True)
        assert outcome.status is ToolOutcomeStatus.INVALID
        assert outcome.http_status is None
        assert await harness.votes(41) == [0]

    async def test_a_missing_path_parameter_is_invalid(self, harness: ToolHarness) -> None:
        """Check that a call without the path parameter the tool needs is invalid, without any HTTP call.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        outcome = await harness.call("request-status-get", "owner", {})
        assert outcome.status is ToolOutcomeStatus.INVALID
        assert outcome.http_status is None
