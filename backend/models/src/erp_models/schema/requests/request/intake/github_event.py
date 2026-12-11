from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.request.intake.enums import GithubEventAction, GithubStateReason
from erp_models.schema.requests.request.intake.exceptions import (
    SEGithubRequestEventInvalidAction,
    SEGithubRequestEventInvalidLabel,
    SEGithubRequestEventInvalidMilestone,
    SEGithubRequestEventInvalidOccurredAt,
    SEGithubRequestEventInvalidReason,
    SEGithubRequestEventInvalidRelease,
    SEGithubRequestEventInvalidRequest,
    SEGithubRequestEventInvalidStateReason,
    SEGithubRequestEventInvalidTitle,
    SEGithubRequestEventMissingRelease,
    SEGithubRequestEventMissingRequest,
)


class GithubRequestEvent(FrozenErpModel):
    """The part of a GitHub issue or release event that moves a request.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        REQUEST_MIN (int): The smallest issue number.
        RELEASE_PREFIX (str): The prefix GitHub puts before a release tag.
        action (GithubEventAction): What happened on GitHub.
        request (Optional[int]): The issue number of the USER ticket.
        title (Optional[str]): The issue's title.
        label (Optional[str]): The label added.
        milestone (Optional[str]): The title of the milestone set.
        state_reason (Optional[GithubStateReason]): GitHub's reason for closing, with its underscores read as hyphens.
        reason (Optional[str]): The maintainer's reason for declining.
        release (Optional[str]): The tag of the published release, without its prefix.
        occurred_at (datetime): When it happened, with a time zone.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1
    RELEASE_PREFIX: ClassVar[str] = "v"

    action: GithubEventAction = Field(description="What happened on GitHub.")
    request: Optional[int] = Field(default=None, description="The issue number of the USER ticket.")
    title: Optional[str] = Field(default=None, description="The issue's title.")
    label: Optional[str] = Field(default=None, description="The label added.")
    milestone: Optional[str] = Field(default=None, description="The title of the milestone set.")
    state_reason: Optional[GithubStateReason] = Field(
        default=None, description="GitHub's reason for closing, with its underscores read as hyphens."
    )
    reason: Optional[str] = Field(default=None, description="The maintainer's reason for declining.")
    release: Optional[str] = Field(default=None, description="The tag of the published release, without its prefix.")
    occurred_at: datetime = Field(description="When it happened, with a time zone.")

    ##############
    # Validators #
    ##############

    @field_validator("action", mode="before")
    def validate_action(cls, value: JsonValue) -> JsonValue:
        """Validate ``action``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The action.

        Raises:
            SEGithubRequestEventInvalidAction: When it is not one of the GithubEventAction values.
        """
        if isinstance(value, GithubEventAction):
            return value
        if not isinstance(value, str) or value not in {member.value for member in GithubEventAction}:
            raise SEGithubRequestEventInvalidAction(
                f"Invalid action: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in GithubEventAction)}."
            )
        return value

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The request, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidRequest: When it is not an integer of the minimum or more.
        """
        if value is None:
            return cls.model_fields["request"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEGithubRequestEventInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("title", mode="before")
    def validate_title(cls, value: JsonValue) -> JsonValue:
        """Validate ``title``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The title, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidTitle: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["title"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEGithubRequestEventInvalidTitle(
                f"Invalid title: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("label", mode="before")
    def validate_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The label, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidLabel: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["label"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEGithubRequestEventInvalidLabel(
                f"Invalid label: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("milestone", mode="before")
    def validate_milestone(cls, value: JsonValue) -> JsonValue:
        """Validate ``milestone``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The milestone, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidMilestone: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["milestone"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEGithubRequestEventInvalidMilestone(
                f"Invalid milestone: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("state_reason", mode="before")
    def validate_state_reason(cls, value: JsonValue) -> JsonValue:
        """Validate ``state_reason``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The state reason, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidStateReason: When it is not one of the GithubStateReason values.
        """
        if value is None:
            return cls.model_fields["state_reason"].get_default(call_default_factory=True)
        if isinstance(value, GithubStateReason):
            return value
        if isinstance(value, str):
            value = value.strip().replace("_", "-")
        if not isinstance(value, str) or value not in {member.value for member in GithubStateReason}:
            raise SEGithubRequestEventInvalidStateReason(
                f"Invalid state_reason: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in GithubStateReason)}."
            )
        return value

    @field_validator("reason", mode="before")
    def validate_reason(cls, value: JsonValue) -> JsonValue:
        """Validate ``reason``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The reason, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidReason: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["reason"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEGithubRequestEventInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("release", mode="before")
    def validate_release(cls, value: JsonValue) -> JsonValue:
        """Validate ``release``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The release, or its default for ``None``.

        Raises:
            SEGithubRequestEventInvalidRelease: When it is not three numbers separated by dots.
        """
        if value is None:
            return cls.model_fields["release"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEGithubRequestEventInvalidRelease(
                f"Invalid release: {value!r}. "  # noqa: E501
                "Must be three numbers separated by dots, such as 3.4.0."
            )
        tag = value.strip()
        if tag.startswith(cls.RELEASE_PREFIX):
            tag = tag[len(cls.RELEASE_PREFIX) :]
        if not RequestStatus.RELEASE_PATTERN.fullmatch(tag):
            raise SEGithubRequestEventInvalidRelease(
                f"Invalid release: {value!r}. "  # noqa: E501
                "Must be three numbers separated by dots, such as 3.4.0."
            )
        return tag

    @field_validator("occurred_at", mode="before")
    def validate_occurred_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``occurred_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The occurred at.

        Raises:
            SEGithubRequestEventInvalidOccurredAt: When it is not a moment with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEGithubRequestEventInvalidOccurredAt(
                    f"Invalid occurred_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEGithubRequestEventInvalidOccurredAt(
                f"Invalid occurred_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @model_validator(mode="after")
    def validate_event(self) -> GithubRequestEvent:
        """Check that the event names what its action needs.

        Returns:
            GithubRequestEvent: The same model.

        Raises:
            SEGithubRequestEventMissingRelease: When a release is published without its tag.
            SEGithubRequestEventMissingRequest: When an action other than a published release has no request.
        """
        if self.action is GithubEventAction.PUBLISHED:
            if self.release is None:
                raise SEGithubRequestEventMissingRelease(
                    f"Invalid release: {self.release!r}. "  # noqa: E501
                    "Must be set when the action is published."
                )
        elif self.request is None:
            raise SEGithubRequestEventMissingRequest(
                f"Invalid request: {self.request!r}. "  # noqa: E501
                "Must be set when the action is not published."
            )
        return self
