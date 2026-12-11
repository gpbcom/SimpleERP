from __future__ import annotations

# Standard library imports
from typing import Dict, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.erp_model import ErpModel
from erp_models.paging.exceptions.page_filter_exceptions import SEIssueFilterInvalidState
from erp_models.paging.page_filter import PageFilter


class IssueFilter(PageFilter, ErpModel):
    """The query parameters of a list of USER features or USER tickets (S-F25-L02, S-F25-L03).

    Attributes:
        state (Optional[str]): Keep the issues in this state.

    Notes:
        The fields of ``PageFilter`` come first, then ``state``: the order of the query parameters of the lists.
    """

    model_config = ConfigDict(extra="ignore")

    state: Optional[str] = Field(default=None, description="Keep the issues in this state.")

    ##############
    # Validators #
    ##############

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text as it was sent, or the default when ``None``.

        Raises:
            SEIssueFilterInvalidState: When it is not a text.
        """
        return cls._checked_text("state", value, SEIssueFilterInvalidState)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def filters(self) -> Dict[str, str]:
        """Return the filters of the list that were sent, by name.

        Returns:
            Dict[str, str]: The ``state`` filter when it was sent, else an empty mapping.
        """
        return {} if self.state is None else {"state": self.state}
