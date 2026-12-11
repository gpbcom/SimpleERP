from __future__ import annotations

import logging
from typing import Dict, List, Set

import pytest
from pydantic import JsonValue
from starlette.testclient import TestClient

from tests.api.assistant_mcp_server.helpers import list_tools, records_of

READ_TOOLS = {
    "budget-get",
    "budget-notice-list",
    "cost-request-get",
    "cost-request-list",
    "run-admission-get",
    "request-notice-list",
    "request-status-list",
    "request-status-get",
    "request-vote-list",
    "request-comment-list",
    "request-factory-offer-get",
    "request-vote-company-list",
}


class TestToolsList:
    def names(self, client: TestClient, role: str) -> Set[str]:
        return {tool["name"] for tool in list_tools(client, role)}

    def id_properties(self, node: JsonValue) -> List[Dict[str, JsonValue]]:
        found: List[Dict[str, JsonValue]] = []
        if isinstance(node, dict):
            properties = node.get("properties")
            if isinstance(properties, dict):
                found += [value for key, value in properties.items() if key.endswith("_id") and isinstance(value, dict)]
            for value in node.values():
                found += self.id_properties(value)
        elif isinstance(node, list):
            for value in node:
                found += self.id_properties(value)
        return found

    @pytest.mark.parametrize("role", ["owner", "administrator"])
    def test_a_customer_role_sees_the_request_tools_it_may_use(self, client: TestClient, role: str) -> None:
        names = self.names(client, role)
        assert {"request-status-get", "request-vote-cast"} <= names
        assert "request-factory-offer" not in names

    def test_a_maintainer_sees_the_factory_offer(self, client: TestClient) -> None:
        assert "request-factory-offer" in self.names(client, "maintainer")

    def test_a_caller_without_a_role_sees_no_tool(self, client: TestClient) -> None:
        assert list_tools(client) == []

    def test_an_unknown_role_sees_no_tool(self, client: TestClient) -> None:
        assert list_tools(client, "stranger") == []

    def test_each_tool_has_a_description_and_an_input_schema(self, client: TestClient) -> None:
        for tool in list_tools(client, "owner"):
            assert tool["description"]
            assert tool["inputSchema"]["type"] == "object"

    def test_a_path_parameter_is_a_required_property(self, client: TestClient) -> None:
        tools: Dict[str, Dict[str, JsonValue]] = {tool["name"]: tool for tool in list_tools(client, "owner")}
        schema = tools["request-status-get"]["inputSchema"]
        assert "request_id" in schema["properties"]
        assert "request_id" in schema["required"]

    def test_the_read_only_hint_is_true_exactly_for_the_read_tools(self, client: TestClient) -> None:
        tools = list_tools(client, "owner")
        read_only = {tool["name"] for tool in tools if tool["annotations"]["readOnlyHint"]}
        assert read_only == READ_TOOLS & {tool["name"] for tool in tools}
        assert "request-vote-cast" not in read_only

    def test_a_write_tool_asks_for_the_confirmation(self, client: TestClient) -> None:
        tools = {tool["name"]: tool for tool in list_tools(client, "owner")}
        assert "confirmed" in tools["request-vote-cast"]["inputSchema"]["properties"]
        assert "confirmed" not in tools["request-status-get"]["inputSchema"]["properties"]

    def test_the_list_starts_with_a_record_at_info(self, client: TestClient, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG):
            caplog.clear()
            list_tools(client, "owner", "Acme")
        records = records_of(caplog)
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    def test_a_blank_company_header_lists_what_no_header_lists(self, client: TestClient) -> None:
        blank = {tool["name"] for tool in list_tools(client, "owner", "   ")}
        assert blank == self.names(client, "owner")

    def test_the_input_schemas_keep_plain_strings_for_the_ids(self, client: TestClient) -> None:
        properties = [prop for tool in list_tools(client, "owner") for prop in self.id_properties(tool["inputSchema"])]
        assert properties
        for prop in properties:
            assert prop.get("type") in {"string", "integer"}
            assert "$ref" not in prop
