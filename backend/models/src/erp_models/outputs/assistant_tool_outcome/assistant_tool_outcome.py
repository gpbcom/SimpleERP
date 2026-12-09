from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional

# Third-party imports
from pydantic import Field, JsonValue, TypeAdapter, ValidationError, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.outputs.assistant_tool_outcome.enums import ToolOutcomeStatus
from erp_models.outputs.assistant_tool_outcome.exceptions import (
    SEAssistantToolOutcomeInvalidContent,
    SEAssistantToolOutcomeInvalidHttpStatus,
    SEAssistantToolOutcomeInvalidMessage,
    SEAssistantToolOutcomeInvalidStatus,
    SEAssistantToolOutcomeInvalidTool,
)


class AssistantToolOutcome(FrozenErpModel):
    """How one tool call ended, with an answer in plain words (BR-F3-34, BR-F25-09).

    Attributes:
        HTTP_STATUS_MIN (int): The smallest HTTP status.
        HTTP_STATUS_MAX (int): The largest HTTP status.
        JSON_ADAPTER (TypeAdapter[JsonValue]): Checks that a content is JSON.
        tool (str): The name of the tool or skill that was called.
        status (ToolOutcomeStatus): How the call ended.
        message (str): The answer, in plain words.
        http_status (Optional[int]): The HTTP status of the endpoint, when it was called.
        content (JsonValue): The endpoint's answer or its problem.
    """

    HTTP_STATUS_MIN: ClassVar[int] = 100
    HTTP_STATUS_MAX: ClassVar[int] = 599
    JSON_ADAPTER: ClassVar[TypeAdapter[JsonValue]] = TypeAdapter(JsonValue)

    tool: str = Field(description="The name of the tool or skill that was called.")
    status: ToolOutcomeStatus = Field(description="How the call ended.")
    message: str = Field(description="The answer, in plain words.")
    http_status: Optional[int] = Field(default=None, description="The HTTP status of the endpoint, when called.")
    content: JsonValue = Field(default=None, description="The endpoint's answer or its problem.")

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
            SEAssistantToolOutcomeInvalidTool: When it is not a text that is not empty.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEAssistantToolOutcomeInvalidTool(
                f"Invalid tool: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The status, as text.

        Raises:
            SEAssistantToolOutcomeInvalidStatus: When it is not a ``ToolOutcomeStatus`` or its value.
        """
        if not isinstance(value, str) or value not in {status.value for status in ToolOutcomeStatus}:
            raise SEAssistantToolOutcomeInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                "Must be one of the values of ToolOutcomeStatus."
            )
        return str(value)

    @field_validator("message", mode="before")
    def validate_message(cls, value: JsonValue) -> JsonValue:
        """Validate ``message``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The message, stripped.

        Raises:
            SEAssistantToolOutcomeInvalidMessage: When it is not a text that is not empty.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEAssistantToolOutcomeInvalidMessage(
                f"Invalid message: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("http_status", mode="before")
    def validate_http_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``http_status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The HTTP status, or ``None``.

        Raises:
            SEAssistantToolOutcomeInvalidHttpStatus: When it is not an integer in the bounds.
        """
        if value is None:
            return None
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not cls.HTTP_STATUS_MIN <= value <= cls.HTTP_STATUS_MAX
        ):
            raise SEAssistantToolOutcomeInvalidHttpStatus(
                f"Invalid http_status: {value!r}. "  # noqa: E501
                f"Must be an integer in [{cls.HTTP_STATUS_MIN}, {cls.HTTP_STATUS_MAX}]."
            )
        return value

    @field_validator("content", mode="before")
    def validate_content(cls, value: JsonValue) -> JsonValue:
        """Validate ``content``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The content.

        Raises:
            SEAssistantToolOutcomeInvalidContent: When it is not a JSON value.
        """
        try:
            cls.JSON_ADAPTER.validate_python(value)
        except ValidationError as error:
            raise SEAssistantToolOutcomeInvalidContent(
                f"Invalid content: {value!r}. "  # noqa: E501
                "Must be a JSON value."
            ) from error
        return value

    @model_validator(mode="after")
    def validate_status_and_http_status(self) -> AssistantToolOutcome:
        """Check the HTTP status against the status.

        Returns:
            AssistantToolOutcome: This outcome.

        Raises:
            SEAssistantToolOutcomeInvalidHttpStatus: When a served outcome has no 2xx status, or a
                confirmation has one.
        """
        if self.status == ToolOutcomeStatus.SERVED and (self.http_status is None or not 200 <= self.http_status <= 299):
            raise SEAssistantToolOutcomeInvalidHttpStatus(
                f"Invalid http_status: {self.http_status!r}. "  # noqa: E501
                "A served outcome needs a status in [200, 299]."
            )
        if self.status == ToolOutcomeStatus.CONFIRMATION_NEEDED and self.http_status is not None:
            raise SEAssistantToolOutcomeInvalidHttpStatus(
                f"Invalid http_status: {self.http_status!r}. "  # noqa: E501
                "A confirmation needed has no status."
            )
        return self
