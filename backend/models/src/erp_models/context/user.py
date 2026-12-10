from __future__ import annotations

# Standard library imports
from typing import Union

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.context.exceptions.user_context_exceptions import (
    SEUserContextInvalidCompanyId,
    SEUserContextInvalidUserId,
)
from erp_models.ids.company_id import CompanyId
from erp_models.ids.user_id import UserId


class UserContext(FrozenErpModel):
    """The user and the company a request acts for.

    Attributes:
        user_id (UserId): The identifier of the user.
        company_id (CompanyId): The company the user acts in.
    """

    user_id: UserId = Field(description="The identifier of the user, a non-empty text.")
    company_id: CompanyId = Field(description="The company the user acts in.")

    @field_validator("user_id", mode="before")
    def validate_user_id(cls, value: Union[JsonValue, UserId]) -> JsonValue:
        """Validate ``user_id``.

        Args:
            value (Union[JsonValue, UserId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SEUserContextInvalidUserId: When it is not a text, or is empty.
        """
        text = UserId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEUserContextInvalidUserId(
                f"Invalid user_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: Union[JsonValue, CompanyId]) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (Union[JsonValue, CompanyId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SEUserContextInvalidCompanyId: When it is not a text, or is empty.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEUserContextInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()
