from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.exceptions import (
    SERequestNoticeInvalidAiDisclosed,
    SERequestNoticeInvalidChannel,
    SERequestNoticeInvalidCompany,
    SERequestNoticeInvalidCreatedAt,
    SERequestNoticeInvalidFactoryLink,
    SERequestNoticeInvalidKind,
    SERequestNoticeInvalidReason,
    SERequestNoticeInvalidRelease,
    SERequestNoticeInvalidReporter,
    SERequestNoticeInvalidRequest,
    SERequestNoticeInvalidStatus,
    SERequestNoticeInvalidText,
)
from erp_models.records.request.status import RequestStatus


class RequestNotice(FrozenErpModel):
    """One notice to one recipient on one channel (BR-F25-09).

    Attributes:
        REQUEST_MIN (int): The smallest request number.
        TEXT_LENGTH_MAX (int): The longest text.
        request (int): The number of the request.
        company (CompanyId): The company told.
        reporter (Optional[str]): The person told, None for a voting company.
        channel (NoticeChannel): Where the notice reaches the person.
        kind (NoticeKind): What the notice tells.
        status (RequestState): The status the notice tells.
        release (Optional[str]): The release that ships the request.
        reason (Optional[str]): The reason, in plain words.
        text (str): The plain words, the AI disclosure included.
        ai_disclosed (bool): Whether the notice says an AI wrote it.
        factory_link (Optional[str]): The link to the feature factory, None until it exists.
        created_at (datetime): When the notice was made, timezone-aware.
    """

    REQUEST_MIN: ClassVar[int] = 1
    TEXT_LENGTH_MAX: ClassVar[int] = 2000

    model_config = ConfigDict(extra="forbid", frozen=True)

    request: int = Field(description="The number of the request.")
    company: CompanyId = Field(description="The company told.")
    reporter: Optional[str] = Field(default=None, description="The person told, None for a voting company.")
    channel: NoticeChannel = Field(description="Where the notice reaches the person.")
    kind: NoticeKind = Field(description="What the notice tells.")
    status: RequestState = Field(description="The status the notice tells.")
    release: Optional[str] = Field(default=None, description="The release that ships the request.")
    reason: Optional[str] = Field(default=None, description="The reason, in plain words.")
    text: str = Field(description="The plain words, the AI disclosure included.")
    ai_disclosed: bool = Field(default=True, description="Whether the notice says an AI wrote it.")
    factory_link: Optional[str] = Field(
        default=None, description="The link to the feature factory, None until it exists."
    )
    created_at: datetime = Field(description="When the notice was made, timezone-aware.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SERequestNoticeInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestNoticeInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestNoticeInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestNoticeInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("reporter", mode="before")
    def validate_reporter(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporter``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestNoticeInvalidReporter: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["reporter"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestNoticeInvalidReporter(
                f"Invalid reporter: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("channel", mode="before")
    def validate_channel(cls, value: JsonValue) -> JsonValue:
        """Validate ``channel``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``NoticeChannel`` or its value.

        Raises:
            SERequestNoticeInvalidChannel: When it is not one of the values.
        """
        if isinstance(value, NoticeChannel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in NoticeChannel}:
            raise SERequestNoticeInvalidChannel(
                f"Invalid channel: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in NoticeChannel)}."
            )
        return value

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``NoticeKind`` or its value.

        Raises:
            SERequestNoticeInvalidKind: When it is not one of the values.
        """
        if isinstance(value, NoticeKind):
            return value
        if not isinstance(value, str) or value not in {member.value for member in NoticeKind}:
            raise SERequestNoticeInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in NoticeKind)}."
            )
        return value

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``RequestState`` or its value.

        Raises:
            SERequestNoticeInvalidStatus: When it is not one of the values.
        """
        if isinstance(value, RequestState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestState}:
            raise SERequestNoticeInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in RequestState)}."
            )
        return value

    @field_validator("release", mode="before")
    def validate_release(cls, value: JsonValue) -> JsonValue:
        """Validate ``release``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped release, or the default when ``None``.

        Raises:
            SERequestNoticeInvalidRelease: When it is not made of three numbers separated by dots.
        """
        if value is None:
            return cls.model_fields["release"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not RequestStatus.RELEASE_PATTERN.fullmatch(value.strip()):
            raise SERequestNoticeInvalidRelease(
                f"Invalid release: {value!r}. "  # noqa: E501
                "Must be three numbers separated by dots, such as 3.4.0."
            )
        return value.strip()

    @field_validator("reason", mode="before")
    def validate_reason(cls, value: JsonValue) -> JsonValue:
        """Validate ``reason``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestNoticeInvalidReason: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["reason"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestNoticeInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("text", mode="before")
    def validate_text(cls, value: JsonValue) -> JsonValue:
        """Validate ``text``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestNoticeInvalidText: When it is not a non-empty text of ``TEXT_LENGTH_MAX`` characters or fewer.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.TEXT_LENGTH_MAX:
            raise SERequestNoticeInvalidText(
                f"Invalid text: {value!r}. "  # noqa: E501
                f"Must be a non-empty text of {cls.TEXT_LENGTH_MAX} characters or fewer."
            )
        return value.strip()

    @field_validator("ai_disclosed", mode="before")
    def validate_ai_disclosed(cls, value: JsonValue) -> JsonValue:
        """Validate ``ai_disclosed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default when ``None``.

        Raises:
            SERequestNoticeInvalidAiDisclosed: When it is not a bool.
        """
        if value is None:
            return cls.model_fields["ai_disclosed"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SERequestNoticeInvalidAiDisclosed(
                f"Invalid ai_disclosed: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("factory_link", mode="before")
    def validate_factory_link(cls, value: JsonValue) -> JsonValue:
        """Validate ``factory_link``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestNoticeInvalidFactoryLink: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["factory_link"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestNoticeInvalidFactoryLink(
                f"Invalid factory_link: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("created_at", mode="before")
    def validate_created_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``created_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SERequestNoticeInvalidCreatedAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestNoticeInvalidCreatedAt(
                    f"Invalid created_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestNoticeInvalidCreatedAt(
                f"Invalid created_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value
