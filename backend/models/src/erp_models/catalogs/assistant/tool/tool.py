from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Tuple

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.catalogs.assistant.tool.enums import ToolEffect
from erp_models.catalogs.assistant.tool.exceptions import (
    SEAssistantToolInvalidEffect,
    SEAssistantToolInvalidMethod,
    SEAssistantToolInvalidName,
    SEAssistantToolInvalidPath,
    SEAssistantToolInvalidRoles,
)


class AssistantTool(FrozenErpModel):
    """One MCP tool and A2A skill, bound to the endpoint it calls (BR-F3-34, D411, D412).

    Attributes:
        NAME_PATTERN (str): The shape of a tool name and of a role name.
        METHODS (Tuple[str, ...]): The HTTP methods a tool may call.
        PATH_PREFIX (str): What every path starts with.
        name (str): The name of the tool.
        method (str): The HTTP method of the endpoint, in upper case.
        path (str): The path of the endpoint.
        roles (Tuple[str, ...]): The roles allowed to call the tool.
        effect (ToolEffect): Whether the tool reads, writes or is irreversible.
    """

    NAME_PATTERN: ClassVar[str] = r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$"
    METHODS: ClassVar[Tuple[str, ...]] = ("DELETE", "GET", "PATCH", "POST", "PUT")
    PATH_PREFIX: ClassVar[str] = "/v1/"

    name: str = Field(description="The name of the tool, in kebab case.")
    method: str = Field(description="The HTTP method of the endpoint the tool calls.")
    path: str = Field(description="The path of the endpoint the tool calls.")
    roles: Tuple[str, ...] = Field(description="The roles allowed to call the tool.")
    effect: ToolEffect = Field(description="Whether the tool reads, writes or is irreversible.")

    @field_validator("name", mode="before")
    def validate_name(cls, value: JsonValue) -> JsonValue:
        """Validate ``name``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped name.

        Raises:
            SEAssistantToolInvalidName: When it is not a text in kebab case.
        """
        if not isinstance(value, str) or not re.fullmatch(cls.NAME_PATTERN, value.strip()):
            raise SEAssistantToolInvalidName(
                f"Invalid name: {value!r}. "  # noqa: E501
                f"Must match {cls.NAME_PATTERN!r}."
            )
        return value.strip()

    @field_validator("method", mode="before")
    def validate_method(cls, value: JsonValue) -> JsonValue:
        """Validate ``method``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped, upper-cased method.

        Raises:
            SEAssistantToolInvalidMethod: When it is not one of ``METHODS``.
        """
        if not isinstance(value, str) or value.strip().upper() not in cls.METHODS:
            raise SEAssistantToolInvalidMethod(
                f"Invalid method: {value!r}. "  # noqa: E501
                f"Must be one of {list(cls.METHODS)!r}."
            )
        return value.strip().upper()

    @field_validator("path", mode="before")
    def validate_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path.

        Raises:
            SEAssistantToolInvalidPath: When it does not start with ``PATH_PREFIX`` or holds a space.
        """
        if not isinstance(value, str):
            raise SEAssistantToolInvalidPath(
                f"Invalid path: {value!r}. "  # noqa: E501
                "Must be a text."
            )
        path = value.strip()
        if not path.startswith(cls.PATH_PREFIX) or re.search(r"\s", path):
            raise SEAssistantToolInvalidPath(
                f"Invalid path: {value!r}. "  # noqa: E501
                f"Must start with {cls.PATH_PREFIX!r} and hold no space."
            )
        return path

    @field_validator("roles", mode="before")
    def validate_roles(cls, value: JsonValue) -> JsonValue:
        """Validate ``roles``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped roles.

        Raises:
            SEAssistantToolInvalidRoles: When it is not a non-empty list of distinct names in kebab case.
        """
        if not isinstance(value, (list, tuple)) or not value:
            raise SEAssistantToolInvalidRoles(
                f"Invalid roles: {value!r}. "  # noqa: E501
                "Must be a non-empty list of texts."
            )
        roles: List[JsonValue] = []
        for role in value:
            if not isinstance(role, str) or not re.fullmatch(cls.NAME_PATTERN, role.strip()):
                raise SEAssistantToolInvalidRoles(
                    f"Invalid roles: {role!r}. "  # noqa: E501
                    f"Each one must match {cls.NAME_PATTERN!r}."
                )
            roles.append(role.strip())
        if len(set(roles)) != len(roles):
            raise SEAssistantToolInvalidRoles(
                f"Invalid roles: {roles!r}. "  # noqa: E501
                "Must hold no duplicate."
            )
        return roles

    @field_validator("effect", mode="before")
    def validate_effect(cls, value: JsonValue) -> JsonValue:
        """Validate ``effect``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The effect value.

        Raises:
            SEAssistantToolInvalidEffect: When it is not a ``ToolEffect`` or its value.
        """
        if isinstance(value, str) and value in {member.value for member in ToolEffect}:
            return str(value)
        raise SEAssistantToolInvalidEffect(
            f"Invalid effect: {value!r}. "  # noqa: E501
            f"Must be one of {[member.value for member in ToolEffect]!r}."
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def operation(self) -> str:
        """Return the operation the tool calls.

        Returns:
            str: The method and the path, as ``GET /v1/request-statuses/{request_id}``.
        """
        return f"{self.method} {self.path}"
