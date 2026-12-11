from __future__ import annotations

# Standard library imports
from typing import Dict, Optional

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.assistant.exceptions import (
    SEAssistantToolCallInvalidArguments,
    SEAssistantToolCallInvalidCompany,
    SEAssistantToolCallInvalidConfirmed,
    SEAssistantToolCallInvalidRole,
    SEAssistantToolCallInvalidTool,
)


class AssistantToolCall(FrozenErpModel):
    """One call of a tool or skill by the assistant, with the caller's rights and confirmation (BR-F3-34).

    Attributes:
        tool (str): The name of the tool or skill to call.
        arguments (Dict[str, JsonValue]): The arguments of the call, by name.
        role (Optional[str]): The caller's role, from the caller's context.
        company (Optional[CompanyId]): The caller's company, from the caller's context.
        confirmed (bool): Whether the person confirmed the call, which a write needs.
    """

    tool: str = Field(description="The name of the tool or skill to call.")
    arguments: Dict[str, JsonValue] = Field(default_factory=dict, description="The arguments of the call, by name.")
    role: Optional[str] = Field(default=None, description="The caller's role, from the caller's context.")
    company: Optional[CompanyId] = Field(default=None, description="The caller's company, from the caller's context.")
    confirmed: bool = Field(default=False, description="Whether the person confirmed the call.")

    ##############
    # Validators #
    ##############

    @field_validator("tool", mode="before")
    def validate_tool(cls, value: JsonValue) -> JsonValue:
        """Validate ``tool``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The tool, stripped.

        Raises:
            SEAssistantToolCallInvalidTool: When it is not a text that is not empty.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEAssistantToolCallInvalidTool(
                f"Invalid tool: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("arguments", mode="before")
    def validate_arguments(cls, value: JsonValue) -> JsonValue:
        """Validate ``arguments``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The arguments, empty for ``None``.

        Raises:
            SEAssistantToolCallInvalidArguments: When it is not a mapping with text keys.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(isinstance(key, str) for key in value):
            raise SEAssistantToolCallInvalidArguments(
                f"Invalid arguments: {value!r}. "  # noqa: E501
                "Must be a mapping whose keys are texts."
            )
        return value

    @field_validator("role", mode="before")
    def validate_role(cls, value: JsonValue) -> JsonValue:
        """Validate ``role``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The role, stripped, or ``None`` when blank.

        Raises:
            SEAssistantToolCallInvalidRole: When it is neither ``None`` nor a text.
        """
        if value is None:
            return None
        if not isinstance(value, str):
            raise SEAssistantToolCallInvalidRole(
                f"Invalid role: {value!r}. "  # noqa: E501
                "Must be a text or None."
            )
        return value.strip() or None

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The company, stripped, or ``None`` when blank.

        Raises:
            SEAssistantToolCallInvalidCompany: When it is neither ``None`` nor a text.
        """
        text = CompanyId.text_of(value)
        if value is None:
            return None
        if not isinstance(text, str):
            raise SEAssistantToolCallInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a text or None."
            )
        return text.strip() or None

    @field_validator("confirmed", mode="before")
    def validate_confirmed(cls, value: JsonValue) -> JsonValue:
        """Validate ``confirmed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The confirmation, ``False`` for ``None``.

        Raises:
            SEAssistantToolCallInvalidConfirmed: When it is not a boolean.
        """
        if value is None:
            return False
        if not isinstance(value, bool):
            raise SEAssistantToolCallInvalidConfirmed(
                f"Invalid confirmed: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value
