from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, Optional

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.paging.exceptions import (
    SEListingQueryInvalidCompany,
    SEListingQueryInvalidFilters,
    SEListingQueryInvalidLimit,
    SEListingQueryInvalidOffset,
    SEListingQueryInvalidView,
)
from erp_models.schema.requests.github.read.enums import ReadView


class ListingQuery(FrozenErpModel):
    """What a repository filters, sorts and pages in the database to list rows.

    Attributes:
        OFFSET_MIN (int): The smallest ``offset``.
        LIMIT_MIN (int): The smallest ``limit``.
        LIMIT_MAX (int): The largest ``limit``.
        view (Optional[ReadView]): The saved view, or ``None`` for the whole list.
        company (Optional[CompanyId]): The company whose rows are listed, or ``None`` for every company.
        filters (Dict[str, str]): The filters, one value for each column name.
        offset (int): How many matching rows to skip.
        limit (int): How many rows at most to return.
    """

    OFFSET_MIN: ClassVar[int] = 0
    LIMIT_MIN: ClassVar[int] = 1
    LIMIT_MAX: ClassVar[int] = 200

    view: Optional[ReadView] = Field(default=None, description="The saved view, or null for the whole list.")
    company: Optional[CompanyId] = Field(
        default=None, description="The company whose rows are listed, or null for every company."
    )
    filters: Dict[str, str] = Field(default_factory=dict, description="The filters, one value for each column name.")
    offset: int = Field(default=0, description="How many matching rows to skip.")
    limit: int = Field(default=50, description="How many rows at most to return, 1 to 200.")

    ##############
    # Validators #
    ##############

    @field_validator("view", mode="before")
    def validate_view(cls, value: JsonValue) -> JsonValue:
        """Validate ``view``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The view, or the default when ``None``.

        Raises:
            SEListingQueryInvalidView: When it is not one of the values of ``ReadView``.
        """
        if value is None:
            return None
        if isinstance(value, ReadView):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ReadView}:
            raise SEListingQueryInvalidView(
                f"Invalid view: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in ReadView)}."
            )
        return value

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SEListingQueryInvalidCompany: When it is not a non-empty text.
        """
        if value is None:
            return None
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEListingQueryInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("filters", mode="before")
    def validate_filters(cls, value: JsonValue) -> JsonValue:
        """Validate ``filters``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The filters, or the default when ``None``.

        Raises:
            SEListingQueryInvalidFilters: When it is not a mapping of texts to texts.
        """
        if value is None:
            return cls.model_fields["filters"].get_default(call_default_factory=True)
        if not isinstance(value, dict) or not all(isinstance(item, str) for item in value.values()):
            raise SEListingQueryInvalidFilters(
                f"Invalid filters: {value!r}. "  # noqa: E501
                "Must map each column name to a text."
            )
        return value

    @field_validator("offset", mode="before")
    def validate_offset(cls, value: JsonValue) -> JsonValue:
        """Validate ``offset``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEListingQueryInvalidOffset: When it is not an integer of ``OFFSET_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["offset"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OFFSET_MIN:
            raise SEListingQueryInvalidOffset(
                f"Invalid offset: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.OFFSET_MIN} or more."
            )
        return value

    @field_validator("limit", mode="before")
    def validate_limit(cls, value: JsonValue) -> JsonValue:
        """Validate ``limit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEListingQueryInvalidLimit: When it is not an integer in ``[LIMIT_MIN, LIMIT_MAX]``.
        """
        if value is None:
            return cls.model_fields["limit"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or not cls.LIMIT_MIN <= value <= cls.LIMIT_MAX:
            raise SEListingQueryInvalidLimit(
                f"Invalid limit: {value!r}. "  # noqa: E501
                f"Must be in [{cls.LIMIT_MIN}, {cls.LIMIT_MAX}]."
            )
        return value
