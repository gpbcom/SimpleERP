from __future__ import annotations

# Standard library imports
from typing import Union

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.context.exceptions.request_context_exceptions import (
    SERequestContextInvalidRequestId,
    SERequestContextInvalidUser,
)
from erp_models.context.user import UserContext
from erp_models.ids.request_id import RequestId


class RequestContext(FrozenErpModel):
    """What every request carries to the service and storage layers.

    Attributes:
        user (UserContext): The user and company the request acts for.
        request_id (RequestId): The identifier of the request.
    """

    user: UserContext = Field(description="The user and company the request acts for.")
    request_id: RequestId = Field(description="The identifier of the request, a non-empty text.")

    @field_validator("user", mode="before")
    def validate_user(cls, value: Union[JsonValue, UserContext]) -> Union[JsonValue, UserContext]:
        """Validate ``user``.

        Args:
            value (Union[JsonValue, UserContext]): The raw input.

        Returns:
            Union[JsonValue, UserContext]: The user context, or its raw form for Pydantic to build.

        Raises:
            SERequestContextInvalidUser: When it is neither a ``UserContext`` nor its mapping.
        """
        if not isinstance(value, (UserContext, dict)):
            raise SERequestContextInvalidUser(
                f"Invalid user: {value!r}. "  # noqa: E501
                "Must be a UserContext."
            )
        return value

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: Union[JsonValue, RequestId]) -> JsonValue:
        """Validate ``request_id``.

        Args:
            value (Union[JsonValue, RequestId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SERequestContextInvalidRequestId: When it is not a text, or is empty.
        """
        text = RequestId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestContextInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()
