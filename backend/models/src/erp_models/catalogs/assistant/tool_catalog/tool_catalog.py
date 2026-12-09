from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Optional, Self, Tuple, Type, Union

# Third-party imports
from pydantic import Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.catalogs.assistant.tool.tool import AssistantTool
from erp_models.catalogs.assistant.tool_catalog.exceptions import (
    SEAssistantToolCatalogInvalidExcluded,
    SEAssistantToolCatalogInvalidTools,
    SEAssistantToolCatalogUnreadable,
)
from erp_models.catalogs.yaml_catalog.yaml_catalog import YamlCatalog


class AssistantToolCatalog(YamlCatalog):
    """The MCP tools and A2A skills of the assistant, and the endpoints left out (BR-F3-34, D411, D412).

    Attributes:
        UNREADABLE (Type[Exception]): The exception ``load`` raises when the file cannot be read.
        EXCLUDED_PATTERN (str): The shape of an excluded operation.
        tools (Tuple[AssistantTool, ...]): The tools, in catalogue order.
        excluded (Tuple[str, ...]): The operations that have no tool, each as ``METHOD /path``.

    Notes:
        The data is in ``conf/catalogs/``, never in code.
    """

    UNREADABLE: ClassVar[Type[Exception]] = SEAssistantToolCatalogUnreadable
    EXCLUDED_PATTERN: ClassVar[str] = r"^(DELETE|GET|PATCH|POST|PUT) /\S*$"

    tools: Tuple[AssistantTool, ...] = Field(description="The tools, in catalogue order.")
    excluded: Tuple[str, ...] = Field(default=(), description="The operations that have no tool.")

    @field_validator("tools", mode="before")
    def validate_tools(cls, value: JsonValue) -> Union[JsonValue, List[AssistantTool]]:
        """Validate ``tools``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, List[AssistantTool]]: The tools, each validated.

        Raises:
            SEAssistantToolCatalogInvalidTools: When it is not a non-empty list, or a name or an operation repeats.
        """
        if not isinstance(value, (list, tuple)) or not value:
            raise SEAssistantToolCatalogInvalidTools(
                f"Invalid tools: {value!r}. "  # noqa: E501
                "Must be a non-empty list."
            )
        tools: List[AssistantTool] = [
            entry if isinstance(entry, AssistantTool) else AssistantTool.model_validate(entry) for entry in value
        ]
        names = [tool.name for tool in tools]
        operations = [tool.operation for tool in tools]
        if len(set(names)) != len(names) or len(set(operations)) != len(operations):
            raise SEAssistantToolCatalogInvalidTools(
                "Invalid tools. "  # noqa: E501
                "Names and operations must be unique."
            )
        return tools

    @field_validator("excluded", mode="before")
    def validate_excluded(cls, value: JsonValue) -> JsonValue:
        """Validate ``excluded``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped operations, empty for ``None``.

        Raises:
            SEAssistantToolCatalogInvalidExcluded: When it is not a list of distinct operations.
        """
        if value is None:
            return []
        if not isinstance(value, (list, tuple)):
            raise SEAssistantToolCatalogInvalidExcluded(
                f"Invalid excluded: {value!r}. "  # noqa: E501
                "Must be a list of texts."
            )
        excluded: List[JsonValue] = []
        for entry in value:
            if not isinstance(entry, str) or not re.fullmatch(cls.EXCLUDED_PATTERN, entry.strip()):
                raise SEAssistantToolCatalogInvalidExcluded(
                    f"Invalid excluded: {entry!r}. "  # noqa: E501
                    f"Each one must match {cls.EXCLUDED_PATTERN!r}."
                )
            excluded.append(entry.strip())
        if len(set(excluded)) != len(excluded):
            raise SEAssistantToolCatalogInvalidExcluded(
                f"Invalid excluded: {excluded!r}. "  # noqa: E501
                "Must hold no duplicate."
            )
        return excluded

    @model_validator(mode="after")
    def validate_operations(self) -> Self:
        """Refuse an operation that is both a tool and excluded.

        Returns:
            Self: The catalogue.

        Raises:
            SEAssistantToolCatalogInvalidExcluded: When an excluded operation has a tool.
        """
        both = {tool.operation for tool in self.tools} & set(self.excluded)
        if both:
            raise SEAssistantToolCatalogInvalidExcluded(
                f"Invalid excluded: {sorted(both)!r}. "  # noqa: E501
                "Must not be a tool too."
            )
        return self

    ############################
    # Publicly Exposed Methods #
    ############################

    def tool(self, name: str) -> Optional[AssistantTool]:
        """Return the tool of one name.

        Args:
            name (str): The name of the tool.

        Returns:
            Optional[AssistantTool]: The tool, or ``None`` when no tool has that name.
        """
        return next((tool for tool in self.tools if tool.name == name), None)

    def tools_for(self, role: Optional[str]) -> Tuple[AssistantTool, ...]:
        """Return the tools one role may call.

        Args:
            role (Optional[str]): The role.

        Returns:
            Tuple[AssistantTool, ...]: The tools whose roles hold the role, in catalogue order.
        """
        if role is None:
            return ()
        return tuple(tool for tool in self.tools if role in tool.roles)
