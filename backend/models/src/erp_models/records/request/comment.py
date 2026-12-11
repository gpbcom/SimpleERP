from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.exceptions import (
    SERequestCommentInvalidCompany,
    SERequestCommentInvalidCreatedAt,
    SERequestCommentInvalidRequest,
    SERequestCommentInvalidText,
)


class RequestComment(FrozenErpModel):
    """One comment a company left on one request (UC-F25-14).

    Attributes:
        REQUEST_MIN (int): The smallest request number.
        TEXT_MAX (int): The most characters a comment holds.
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        request (int): The number of the request.
        company (CompanyId): The commenting company.
        text (str): The comment.
        created_at (datetime): When the comment was left, timezone-aware.
    """

    REQUEST_MIN: ClassVar[int] = 1
    TEXT_MAX: ClassVar[int] = 2000

    model_config = ConfigDict(extra="forbid", frozen=True)

    request: int = Field(description="The number of the request.")
    company: CompanyId = Field(description="The commenting company.")
    text: str = Field(description="The comment.")
    created_at: datetime = Field(description="When the comment was left, timezone-aware.")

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
            SERequestCommentInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestCommentInvalidRequest(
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
            SERequestCommentInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestCommentInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("text", mode="before")
    def validate_text(cls, value: JsonValue) -> JsonValue:
        """Validate ``text``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestCommentInvalidText: When it is not a text of 1 to ``TEXT_MAX`` characters once stripped.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.TEXT_MAX:
            raise SERequestCommentInvalidText(
                f"Invalid text: {value!r}. "  # noqa: E501
                f"Must be 1 to {cls.TEXT_MAX} characters."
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
            SERequestCommentInvalidCreatedAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestCommentInvalidCreatedAt(
                    f"Invalid created_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestCommentInvalidCreatedAt(
                f"Invalid created_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value
