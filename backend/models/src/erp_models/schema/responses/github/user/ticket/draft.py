from __future__ import annotations

# Standard library imports
from typing import List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.ids.record_id import RecordId
from erp_models.records.github.issue.enums import UserTicketLabel
from erp_models.schema.responses.github.user.ticket.exceptions import (
    SETicketDraftInvalidComponentLabel,
    SETicketDraftInvalidLabels,
    SETicketDraftInvalidReference,
    SETicketDraftInvalidReporter,
)


class TicketDraft(BaseModel):
    """The draft of the USER ticket S-F25-03 opens for the next waiting request (UC-F25-03).

    Attributes:
        reference (RecordId): The reference of the waiting request.
        component_label (UserTicketLabel): The component label of the ticket to file.
        labels (List[str]): Every label the ticket gets, at least one.
        reporter (str): The person who reported it.

    Notes:
        A draft holds no text of the request, only what the screen shows: its labels and its reporter.
    """

    model_config = ConfigDict(extra="forbid")

    reference: RecordId = Field(description="The reference of the waiting request.")
    component_label: UserTicketLabel = Field(description="The component label of the ticket to file.")
    labels: List[str] = Field(description="Every label the ticket gets, at least one.")
    reporter: str = Field(description="The person who reported it.")

    ##############
    # Validators #
    ##############

    @field_validator("reference", mode="before")
    def validate_reference(cls, value: JsonValue) -> JsonValue:
        """Validate ``reference``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SETicketDraftInvalidReference: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SETicketDraftInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("component_label", mode="before")
    def validate_component_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``component_label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``UserTicketLabel`` or its value.

        Raises:
            SETicketDraftInvalidComponentLabel: When it is not one of the members of ``UserTicketLabel``.
        """
        if isinstance(value, UserTicketLabel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in UserTicketLabel}:
            raise SETicketDraftInvalidComponentLabel(
                f"Invalid component_label: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in UserTicketLabel)}."
            )
        return value

    @field_validator("labels", mode="before")
    def validate_labels(cls, value: JsonValue) -> JsonValue:
        """Validate ``labels``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped labels.

        Raises:
            SETicketDraftInvalidLabels: When it is not a non-empty list of non-empty texts.
        """
        if (
            not isinstance(value, list)
            or not value
            or not all(isinstance(label, str) and label.strip() for label in value)
        ):
            raise SETicketDraftInvalidLabels(
                f"Invalid labels: {value!r}. "  # noqa: E501
                "Must be a non-empty list of non-empty texts."
            )
        return [str(label).strip() for label in value]

    @field_validator("reporter", mode="before")
    def validate_reporter(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporter``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SETicketDraftInvalidReporter: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SETicketDraftInvalidReporter(
                f"Invalid reporter: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()
