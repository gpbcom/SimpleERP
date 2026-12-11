from __future__ import annotations

from typing import Dict, List

from pydantic import JsonValue
from starlette.testclient import TestClient

from tests.api.assistant_mcp_server.helpers import ACME, call_tool, decline, is_error, outcome_of
from tests.api.v1.request.status.seeder import RequestStatusSeeder


class TestConfirmation:
    """The tests of the confirmation that a write tool of the assistant MCP server waits for."""

    def votes(self, client: TestClient) -> List[JsonValue]:
        """Read the vote count of every request the owner company can list.

        Args:
            client (TestClient): The client of the application.

        Returns:
            List[JsonValue]: The vote count of each listed request.
        """
        outcome = outcome_of(call_tool(client, "request-vote-list", {}, "owner", ACME))
        return [item["votes"] for item in outcome["content"]["items"]]

    async def test_a_vote_without_the_confirmation_waits_for_it(
        self, client: TestClient, seed: RequestStatusSeeder
    ) -> None:
        """Check that a vote cast without ``confirmed`` is answered ``confirmation-needed`` and is not an error.

        Args:
            client (TestClient): The client of the application.
            seed (RequestStatusSeeder): The seeder of the request.
        """
        await seed("sub-0001", 41, ACME)
        decline(client, 41)
        response = call_tool(client, "request-vote-cast", {"body": {"request_id": 41}}, "owner", ACME)
        assert not is_error(response)
        assert outcome_of(response)["status"] == "confirmation-needed"

    async def test_no_vote_is_counted_before_the_confirmation(
        self, client: TestClient, seed: RequestStatusSeeder
    ) -> None:
        """Check that an unconfirmed vote leaves the vote count of the request at zero.

        Args:
            client (TestClient): The client of the application.
            seed (RequestStatusSeeder): The seeder of the request.
        """
        await seed("sub-0001", 41, ACME)
        decline(client, 41)
        call_tool(client, "request-vote-cast", {"body": {"request_id": 41}}, "owner", ACME)
        assert self.votes(client) == [0]

    async def test_the_confirmed_vote_is_counted(self, client: TestClient, seed: RequestStatusSeeder) -> None:
        """Check that the same vote sent again with ``confirmed`` is served and raises the vote count to one.

        Args:
            client (TestClient): The client of the application.
            seed (RequestStatusSeeder): The seeder of the request.
        """
        await seed("sub-0001", 41, ACME)
        decline(client, 41)
        call_tool(client, "request-vote-cast", {"body": {"request_id": 41}}, "owner", ACME)
        arguments: Dict[str, JsonValue] = {"body": {"request_id": 41}, "confirmed": True}
        response = call_tool(client, "request-vote-cast", arguments, "owner", ACME)
        assert outcome_of(response)["status"] == "served"
        assert self.votes(client) == [1]
