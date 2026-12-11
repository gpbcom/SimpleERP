from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.vote.exceptions import (
    SERequestVoteQueryInvalidCompany,
    SERequestVoteQueryInvalidCursor,
    SERequestVoteQueryInvalidLimit,
    SERequestVoteQueryInvalidRequest,
    SERequestVoteQueryInvalidState,
    SERequestVoteQueryInvalidView,
    SERequestVoteQueryInvalidVoter,
)


class RequestVoteQuery(FrozenErpModel):
    """What the list of the company's votes takes to page through them (S-F25-L14).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        LIMIT_MIN (int): The smallest page size.
        LIMIT_MAX (int): The largest page size.
        company (CompanyId): The caller's company, from the header.
        cursor (Optional[str]): The opaque cursor of the next page.
        limit (int): The page size.
        view (Optional[str]): The saved view asked for.
        state (Optional[str]): The vote state to keep.
        request (Optional[str]): The request number to keep.
        voter (Optional[CompanyId]): The voting company to keep, the ``company`` query parameter.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 50

    company: CompanyId = Field(description="The caller's company, from the header.")
    cursor: Optional[str] = Field(default=None, description="The opaque cursor of the next page.")
    limit: int = Field(default=50, description="The page size.")
    view: Optional[str] = Field(default=None, description="The saved view asked for.")
    state: Optional[str] = Field(default=None, description="The vote state to keep.")
    request: Optional[str] = Field(default=None, description="The request number to keep.")
    voter: Optional[CompanyId] = Field(
        default=None, description="The voting company to keep, the company query parameter."
    )

    ##############
    # Validators #
    ##############

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestVoteQueryInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestVoteQueryInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("cursor", mode="before")
    def validate_cursor(cls, value: JsonValue) -> JsonValue:
        """Validate ``cursor``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestVoteQueryInvalidCursor: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["cursor"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestVoteQueryInvalidCursor(
                f"Invalid cursor: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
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
            SERequestVoteQueryInvalidLimit: When it is not an integer within its bounds.
        """
        if value is None:
            return cls.model_fields["limit"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or not cls.LIMIT_MIN <= value <= cls.LIMIT_MAX:
            raise SERequestVoteQueryInvalidLimit(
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
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestVoteQueryInvalidView: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["view"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestVoteQueryInvalidView(
                f"Invalid view: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestVoteQueryInvalidState: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestVoteQueryInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestVoteQueryInvalidRequest: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["request"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestVoteQueryInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("voter", mode="before")
    def validate_voter(cls, value: JsonValue) -> JsonValue:
        """Validate ``voter``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestVoteQueryInvalidVoter: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if value is None:
            return cls.model_fields["voter"].get_default(call_default_factory=True)
        if not isinstance(text, str) or not text.strip():
            raise SERequestVoteQueryInvalidVoter(
                f"Invalid voter: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def filters(self) -> Dict[str, str]:
        """Return the filters that were sent.

        Returns:
            Dict[str, str]: The ``state``, ``request`` and ``company`` (from ``voter``), in that order.
        """
        sent = {
            "state": self.state,
            "request": self.request,
            "company": self.voter.value if self.voter is not None else None,
        }
        return {key: value for key, value in sent.items() if value is not None}
