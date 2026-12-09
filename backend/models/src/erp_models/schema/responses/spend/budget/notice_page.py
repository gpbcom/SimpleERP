from __future__ import annotations

# Standard library imports
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.schema.responses.spend.budget.exceptions import (
    SEBudgetNoticePageInvalidItems,
    SEBudgetNoticePageInvalidPage,
    SEBudgetNoticePageInvalidSize,
    SEBudgetNoticePageInvalidTotal,
)


class BudgetNoticePage(BaseModel):
    """One page of the notices raised on a budget (UC-F25-18: every list is paged, D587).

    Attributes:
        items (List[BudgetNotice]): The notices of the page.
        page (int): The number of the page, from ``PAGE_MIN``.
        size (int): How many notices a page holds at most.
        total (int): How many notices match, all pages together.
        PAGE_MIN (int): The first page.
        SIZE_MIN (int): The smallest page size.
        TOTAL_MIN (int): The smallest total.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    PAGE_MIN: ClassVar[int] = 1
    SIZE_MIN: ClassVar[int] = 1
    TOTAL_MIN: ClassVar[int] = 0

    items: List[BudgetNotice] = Field(default_factory=list, description="The notices of the page.")
    page: int = Field(default=1, description="The number of the page, from the first.")
    size: int = Field(default=50, description="How many notices a page holds at most.")
    total: int = Field(default=0, description="How many notices match, all pages together.")

    ##############
    # Validators #
    ##############

    @field_validator("items", mode="before")
    def validate_items(cls, value: JsonValue) -> JsonValue:
        """Validate ``items``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The items, or an empty list when none is given.

        Raises:
            SEBudgetNoticePageInvalidItems: When it is not a list of ``BudgetNotice`` or of their fields.
        """
        if value is None:
            return []
        if not isinstance(value, list) or not all(isinstance(item, (BudgetNotice, dict)) for item in value):
            raise SEBudgetNoticePageInvalidItems(
                f"Invalid items: {value!r}. "  # noqa: E501
                "Must be a list of BudgetNotice."
            )
        return value

    @field_validator("page", mode="before")
    def validate_page(cls, value: JsonValue) -> int:
        """Validate ``page``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            int: The number, or its default when none is given.

        Raises:
            SEBudgetNoticePageInvalidPage: When it is not a whole number in range.
        """
        if value is None:
            return 1
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.PAGE_MIN:
            raise SEBudgetNoticePageInvalidPage(
                f"Invalid page: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.PAGE_MIN}."
            )
        return value

    @field_validator("size", mode="before")
    def validate_size(cls, value: JsonValue) -> int:
        """Validate ``size``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            int: The number, or its default when none is given.

        Raises:
            SEBudgetNoticePageInvalidSize: When it is not a whole number in range.
        """
        if value is None:
            return 50
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SIZE_MIN:
            raise SEBudgetNoticePageInvalidSize(
                f"Invalid size: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.SIZE_MIN}."
            )
        return value

    @field_validator("total", mode="before")
    def validate_total(cls, value: JsonValue) -> int:
        """Validate ``total``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            int: The number, or its default when none is given.

        Raises:
            SEBudgetNoticePageInvalidTotal: When it is not a whole number in range.
        """
        if value is None:
            return 0
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TOTAL_MIN:
            raise SEBudgetNoticePageInvalidTotal(
                f"Invalid total: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.TOTAL_MIN}."
            )
        return value
