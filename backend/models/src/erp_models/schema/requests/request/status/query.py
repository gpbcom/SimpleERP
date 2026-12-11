from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.status.exceptions import (
    SERequestStatusQueryInvalidCompany,
    SERequestStatusQueryInvalidCursor,
    SERequestStatusQueryInvalidLimit,
    SERequestStatusQueryInvalidState,
    SERequestStatusQueryInvalidStatus,
    SERequestStatusQueryInvalidView,
)


class RequestStatusQuery(FrozenErpModel):
    """What the status list takes to page through one company's requests.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The largest page size.
        company (CompanyId): The caller's company.
        cursor (Optional[str]): The opaque cursor of the next page.
        limit (int): The page size.
        view (Optional[str]): The named view of the list.
        state (Optional[str]): The state filter.
        status (Optional[str]): The status filter.
        filters (Dict[str, str]): The ``state`` and ``status`` that were sent, in that order.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50

    company: CompanyId = Field(description="The caller's company.")
    cursor: Optional[str] = Field(default=None, description="The opaque cursor of the next page.")
    limit: int = Field(default=50, description="The page size.")
    view: Optional[str] = Field(default=None, description="The named view of the list.")
    state: Optional[str] = Field(default=None, description="The state filter.")
    status: Optional[str] = Field(default=None, description="The status filter.")

    ##############
    # Validators #
    ##############

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The company.

        Raises:
            SERequestStatusQueryInvalidCompany: When it is not a text that is not empty.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestStatusQueryInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return text.strip()

    @field_validator("cursor", mode="before")
    def validate_cursor(cls, value: JsonValue) -> JsonValue:
        """Validate ``cursor``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The cursor, or its default for ``None``.

        Raises:
            SERequestStatusQueryInvalidCursor: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["cursor"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestStatusQueryInvalidCursor(
                f"Invalid cursor: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("limit", mode="before")
    def validate_limit(cls, value: JsonValue) -> JsonValue:
        """Validate ``limit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The limit, or its default for ``None``.

        Raises:
            SERequestStatusQueryInvalidLimit: When it is not an integer within its bounds.
        """
        if value is None:
            return cls.model_fields["limit"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or not cls.LIMIT_MIN <= value <= cls.LIMIT_MAX:
            raise SERequestStatusQueryInvalidLimit(
                f"Invalid limit: {value!r}. "  # noqa: E501
                f"Must be an integer from {cls.LIMIT_MIN} to {cls.LIMIT_MAX}."
            )
        return value

    @field_validator("view", mode="before")
    def validate_view(cls, value: JsonValue) -> JsonValue:
        """Validate ``view``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or its default for ``None``.

        Raises:
            SERequestStatusQueryInvalidView: When it is not a text.
        """
        if value is None:
            return cls.model_fields["view"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SERequestStatusQueryInvalidView(
                f"Invalid view: {value!r}. "  # noqa: E501
                "Must be a text."
            )
        return value.strip()

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or its default for ``None``.

        Raises:
            SERequestStatusQueryInvalidState: When it is not a text.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SERequestStatusQueryInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                "Must be a text."
            )
        return value.strip()

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or its default for ``None``.

        Raises:
            SERequestStatusQueryInvalidStatus: When it is not a text.
        """
        if value is None:
            return cls.model_fields["status"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SERequestStatusQueryInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                "Must be a text."
            )
        return value.strip()

    ###########################
    # Publicly Exposed Methods #
    ###########################

    @property
    def filters(self) -> Dict[str, str]:
        """Return the filters that were sent.

        Returns:
            Dict[str, str]: The ``state`` and ``status`` that were sent, in that order.
        """
        sent: Dict[str, str] = {}
        if self.state:
            sent["state"] = self.state
        if self.status:
            sent["status"] = self.status
        return sent
