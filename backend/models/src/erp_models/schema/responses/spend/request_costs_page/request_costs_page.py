from __future__ import annotations

# Standard library imports
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.spend.request_costs.request_costs import RequestCosts
from erp_models.schema.responses.spend.request_costs_page.exceptions import (
    SERequestCostsPageInvalidItems,
    SERequestCostsPageInvalidPage,
    SERequestCostsPageInvalidSize,
    SERequestCostsPageInvalidTotal,
)


class RequestCostsPage(BaseModel):
    """One page of the costs of the requests (UC-F25-18: every list is paged).

    Attributes:
        PAGE_MIN (int): The first page.
        SIZE_MIN (int): The smallest page size.
        SIZE_MAX (int): The largest page size.
        TOTAL_MIN (int): The smallest total.
        items (List[RequestCosts]): The costs of the page.
        page (int): The number of the page, from ``PAGE_MIN``.
        size (int): How many requests a page holds at most.
        total (int): How many requests match, all pages together.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    PAGE_MIN: ClassVar[int] = 1
    SIZE_MIN: ClassVar[int] = 1
    SIZE_MAX: ClassVar[int] = 200
    TOTAL_MIN: ClassVar[int] = 0

    items: List[RequestCosts] = Field(default_factory=list, description="The costs of the page.")
    page: int = Field(default=1, description="The number of the page, from the first.")
    size: int = Field(default=50, description="How many requests a page holds at most.")
    total: int = Field(default=0, description="How many requests match, all pages together.")

    ##############
    # Validators #
    ##############

    @field_validator("items", mode="before")
    def validate_items(cls, value: JsonValue) -> JsonValue:
        """Validate ``items``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The items, or the default for ``None``.

        Raises:
            SERequestCostsPageInvalidItems: When it is not a list of request costs or of mappings of one.
        """
        if value is None:
            return cls.model_fields["items"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, (RequestCosts, dict)) for item in value):
            raise SERequestCostsPageInvalidItems(
                f"Invalid items: {value!r}. "  # noqa: E501
                "Must be a list of request costs."
            )
        return value

    @field_validator("page", mode="before")
    def validate_page(cls, value: JsonValue) -> JsonValue:
        """Validate ``page``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The page, or its default for ``None``.

        Raises:
            SERequestCostsPageInvalidPage: When it is not an integer of ``PAGE_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["page"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.PAGE_MIN:
            raise SERequestCostsPageInvalidPage(
                f"Invalid page: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.PAGE_MIN} or more."
            )
        return value

    @field_validator("size", mode="before")
    def validate_size(cls, value: JsonValue) -> JsonValue:
        """Validate ``size``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The size, or its default for ``None``.

        Raises:
            SERequestCostsPageInvalidSize: When it is not an integer in ``SIZE_MIN`` to ``SIZE_MAX``.
        """
        if value is None:
            return cls.model_fields["size"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or not cls.SIZE_MIN <= value <= cls.SIZE_MAX:
            raise SERequestCostsPageInvalidSize(
                f"Invalid size: {value!r}. "  # noqa: E501
                f"Must be an integer in [{cls.SIZE_MIN}, {cls.SIZE_MAX}]."
            )
        return value

    @field_validator("total", mode="before")
    def validate_total(cls, value: JsonValue) -> JsonValue:
        """Validate ``total``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The total, or its default for ``None``.

        Raises:
            SERequestCostsPageInvalidTotal: When it is not an integer of ``TOTAL_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["total"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TOTAL_MIN:
            raise SERequestCostsPageInvalidTotal(
                f"Invalid total: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.TOTAL_MIN} or more."
            )
        return value
