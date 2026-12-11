from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, RootModel, field_validator, model_validator

# First-party imports
from erp_models.base.text_guard import TextGuard
from erp_models.schema.requests.assistant.exceptions.mcp_tool_arguments_exceptions import SEMcpToolArgumentsInvalidRoot


class McpToolArguments(RootModel[Dict[str, JsonValue]]):
    """The arguments of one MCP tool call.

    Attributes:
        root (Dict[str, JsonValue]): The document, a mapping with text keys.
    """

    model_config = ConfigDict(frozen=True)

    root: Dict[str, JsonValue] = Field(default_factory=dict, description="The document, a mapping with text keys.")

    @field_validator("root", mode="before")
    def validate_root(cls, value: JsonValue) -> JsonValue:
        """Validate ``root``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or an empty one for ``None``.

        Raises:
            SEMcpToolArgumentsInvalidRoot: When it is not a mapping with text keys.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(isinstance(key, str) for key in value):
            raise SEMcpToolArgumentsInvalidRoot(
                f"Invalid root: {type(value).__name__}. "  # noqa: E501
                "Must be a mapping with text keys."
            )
        return value

    @model_validator(mode="before")
    @classmethod
    def refuse_nul_character(cls, value: JsonValue) -> JsonValue:
        """Refuse the NUL character in the raw input.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The input, unchanged.

        Raises:
            SETextGuardNulCharacter: When a text of the input holds the NUL character.
        """
        return TextGuard.refuse_nul(value)
