from __future__ import annotations

import json

import pytest

from erp_models.catalogs.assistant.tool.enums import ToolEffect
from erp_models.schema.responses.agent.input_schema import ToolInputSchema
from tests.api.ai.tool.runner.helpers import ToolHarness


class TestSchema:
    """The tests of the description and the input schema that the tool runner gives each tool."""

    def test_the_description_is_the_summary_of_the_operation(self, harness: ToolHarness) -> None:
        """Check that the description of a tool is the summary of its operation.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        tool = harness.catalog.tool("request-status-get")
        assert tool is not None
        assert harness.runner.description(tool) == "Give the status of one request of the company."

    def test_the_status_tool_requires_the_request_id(self, harness: ToolHarness) -> None:
        """Check that the schema of the status tool is a closed object that requires ``request_id``.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        tool = harness.catalog.tool("request-status-get")
        assert tool is not None
        schema = harness.runner.input_schema(tool).root
        assert schema["type"] == "object"
        assert schema["additionalProperties"] is False
        assert "request_id" in schema["properties"]
        assert "request_id" in schema["required"]

    @pytest.mark.parametrize("name", ["request-report", "request-vote-cast"])
    def test_a_tool_with_a_json_body_has_a_body_property(self, harness: ToolHarness, name: str) -> None:
        """Check that the schema of a tool with a JSON body has a required ``body`` property.

        Args:
            harness (ToolHarness): The application serving, with its runner.
            name (str): The name of the tool.
        """
        tool = harness.catalog.tool(name)
        assert tool is not None
        schema = harness.runner.input_schema(tool).root
        assert "body" in schema["properties"]
        assert "body" in schema["required"]

    def test_only_the_tools_that_are_not_read_have_confirmed(self, harness: ToolHarness) -> None:
        """Check that ``confirmed`` is a property of the schema of every tool that is not a read, and of no other.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        assert len(harness.catalog.tools) > 0
        for tool in harness.catalog.tools:
            properties = harness.runner.input_schema(tool).root["properties"]
            assert ("confirmed" in properties) is (tool.effect is not ToolEffect.READ)

    def test_no_reference_to_the_components_is_left_in_a_schema(self, harness: ToolHarness) -> None:
        """Check that no schema of any tool still holds a reference to the components of the OpenAPI document.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        for tool in harness.catalog.tools:
            assert "#/components/" not in json.dumps(harness.runner.input_schema(tool).root)

    def test_the_schema_is_a_tool_input_schema_model(self, harness: ToolHarness) -> None:
        """Check that the schema of a tool is a ``ToolInputSchema`` model.

        Args:
            harness (ToolHarness): The application serving, with its runner.
        """
        tool = harness.catalog.tool("request-status-get")
        assert tool is not None
        assert isinstance(harness.runner.input_schema(tool), ToolInputSchema)
