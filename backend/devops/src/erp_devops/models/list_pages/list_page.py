from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.list_pages.exceptions.list_page_exceptions import (
    SEListPageInvalidFacets,
    SEListPageInvalidItems,
    SEListPageInvalidNextCursor,
    SEListPageInvalidTotal,
)


class ListPage(BaseModel):
    """One page of a list, the cursor page of the service with its total and facets.

    Attributes:
        TOTAL_MIN (int): The smallest ``total``.
        items (List[Dict[str, JsonValue]]): The rows of the page, one JSON object each.
        next_cursor (Optional[str]): The opaque cursor of the next page, or null on the last page.
        total (int): How many rows match the filters, whatever the page.
        facets (Dict[str, Dict[str, int]]): For each facet, how many matching rows hold each value.

    Notes:
        It rebuilds the ``items`` and ``next_cursor`` of a cursor page, never imported, because ``erp_models`` is
        AGPL (D388).
    """

    TOTAL_MIN: ClassVar[int] = 0

    model_config = ConfigDict(extra="forbid")

    items: List[Dict[str, JsonValue]] = Field(
        default_factory=list, description="The rows of the page, one JSON object each."
    )
    next_cursor: Optional[str] = Field(
        default=None, description="The opaque cursor of the next page, or null on the last page."
    )
    total: int = Field(default=0, description="How many rows match the filters, whatever the page.")
    facets: Dict[str, Dict[str, int]] = Field(
        default_factory=dict, description="For each facet, how many matching rows hold each value."
    )

    ##############
    # Validators #
    ##############

    @field_validator("items", mode="before")
    def validate_items(cls, value: JsonValue) -> JsonValue:
        """Validate ``items``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The rows, or the default when ``None``.

        Raises:
            SEListPageInvalidItems: When it is not a list of objects.
        """
        if value is None:
            return cls.model_fields["items"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(row, dict) for row in value):
            raise SEListPageInvalidItems(
                f"Invalid items: {value!r}. "  # noqa: E501
                "Must be a list of objects."
            )
        return value

    @field_validator("next_cursor", mode="before")
    def validate_next_cursor(cls, value: JsonValue) -> JsonValue:
        """Validate ``next_cursor``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SEListPageInvalidNextCursor: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["next_cursor"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEListPageInvalidNextCursor(
                f"Invalid next_cursor: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("total", mode="before")
    def validate_total(cls, value: JsonValue) -> JsonValue:
        """Validate ``total``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEListPageInvalidTotal: When it is not an integer of ``TOTAL_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["total"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TOTAL_MIN:
            raise SEListPageInvalidTotal(
                f"Invalid total: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.TOTAL_MIN} or more."
            )
        return value

    @field_validator("facets", mode="before")
    def validate_facets(cls, value: JsonValue) -> JsonValue:
        """Validate ``facets``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The facets, or the default when ``None``.

        Raises:
            SEListPageInvalidFacets: When it is not a mapping of facet names to counts of 0 or more.
        """
        if value is None:
            return cls.model_fields["facets"].get_default(call_default_factory=True)
        if not isinstance(value, dict):
            raise SEListPageInvalidFacets(
                f"Invalid facets: {value!r}. "  # noqa: E501
                "Must map each facet to its counts."
            )
        for counts in value.values():
            if not isinstance(counts, dict) or not all(
                isinstance(count, int) and not isinstance(count, bool) and count >= 0 for count in counts.values()
            ):
                raise SEListPageInvalidFacets(
                    f"Invalid facets: {value!r}. "  # noqa: E501
                    "Must hold counts of 0 or more."
                )
        return value
