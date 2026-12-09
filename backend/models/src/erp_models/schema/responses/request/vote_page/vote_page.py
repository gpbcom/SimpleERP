from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.responses.request.vote_page.exceptions import SERequestVotePageInvalidNewThisMonth


class RequestVotePage(ListPage):
    """One page of the company's votes (S-F25-L14).

    Attributes:
        NEW_THIS_MONTH_MIN (int): The smallest ``new_this_month``.
        new_this_month (int): How many votes were cast this month.

    Notes:
        - Each item is ``{"request": int, "state": "counted" or "withdrawn", "company": str, "date": "YYYY-MM-DD"}``.
    """

    NEW_THIS_MONTH_MIN: ClassVar[int] = 0

    new_this_month: int = Field(default=0, description="How many votes were cast this month.")

    ##############
    # Validators #
    ##############

    @field_validator("new_this_month", mode="before")
    def validate_new_this_month(cls, value: JsonValue) -> JsonValue:
        """Validate ``new_this_month``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SERequestVotePageInvalidNewThisMonth: When it is not an integer of ``NEW_THIS_MONTH_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["new_this_month"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.NEW_THIS_MONTH_MIN:
            raise SERequestVotePageInvalidNewThisMonth(
                f"Invalid new_this_month: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.NEW_THIS_MONTH_MIN} or more."
            )
        return value
