from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.paging.exceptions import SEListingCountsInvalidFacets, SEListingCountsInvalidTotal


class ListingCounts(FrozenErpModel):
    """The counts the database returns beside the rows of a list: its total and its facets.

    Attributes:
        TOTAL_MIN (int): The smallest ``total``.
        total (int): How many rows match the filters, whatever the page.
        facets (Dict[str, Dict[str, int]]): For each facet, how many matching rows hold each value.
    """

    TOTAL_MIN: ClassVar[int] = 0

    total: int = Field(default=0, description="How many rows match the filters, whatever the page.")
    facets: Dict[str, Dict[str, int]] = Field(
        default_factory=dict, description="For each facet, how many matching rows hold each value."
    )

    ##############
    # Validators #
    ##############

    @field_validator("total", mode="before")
    def validate_total(cls, value: JsonValue) -> JsonValue:
        """Validate ``total``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEListingCountsInvalidTotal: When it is not an integer of ``TOTAL_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["total"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TOTAL_MIN:
            raise SEListingCountsInvalidTotal(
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
            SEListingCountsInvalidFacets: When it is not a mapping of facet names to counts of 0 or more.
        """
        if value is None:
            return cls.model_fields["facets"].get_default(call_default_factory=True)
        if not isinstance(value, dict):
            raise SEListingCountsInvalidFacets(
                f"Invalid facets: {value!r}. "  # noqa: E501
                "Must map each facet to its counts."
            )
        for counts in value.values():
            if not isinstance(counts, dict) or not all(
                isinstance(count, int) and not isinstance(count, bool) and count >= cls.TOTAL_MIN
                for count in counts.values()
            ):
                raise SEListingCountsInvalidFacets(
                    f"Invalid facets: {value!r}. "  # noqa: E501
                    f"Must hold counts of {cls.TOTAL_MIN} or more."
                )
        return value
