from __future__ import annotations

# Standard library imports
from typing import Dict, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.erp_model import ErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.paging.exceptions.page_filter_exceptions import (
    SERequestFilterInvalidCompany,
    SERequestFilterInvalidKind,
    SERequestFilterInvalidState,
)
from erp_models.paging.page_filter import PageFilter


class RequestFilter(PageFilter, ErpModel):
    """The query parameters of the list of bug or feature requests (S-F25-L01, E-F25-01).

    Attributes:
        company (Optional[CompanyId]): Keep the requests of this company.
        kind (Optional[str]): Keep the requests of this kind.
        state (Optional[str]): Keep the requests in this lifecycle state, such as ``Active``.

    Notes:
        - The fields of ``PageFilter`` come first, then ``company``, ``kind`` and ``state``: the order of the query
          parameters of the list.
        - **No filter value is logged**: a filter may quote a company.
    """

    model_config = ConfigDict(extra="ignore")

    company: Optional[CompanyId] = Field(default=None, description="Keep the requests of this company.")
    kind: Optional[str] = Field(default=None, description="Keep the requests of this kind.")
    state: Optional[str] = Field(default=None, description="Keep the requests in this lifecycle state, such as Active.")

    ##############
    # Validators #
    ##############

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text as it was sent, or the default when ``None``.

        Raises:
            SERequestFilterInvalidCompany: When it is not a text.
        """
        text = CompanyId.text_of(value)
        return cls._checked_text("company", text, SERequestFilterInvalidCompany)

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text as it was sent, or the default when ``None``.

        Raises:
            SERequestFilterInvalidKind: When it is not a text.
        """
        return cls._checked_text("kind", value, SERequestFilterInvalidKind)

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text as it was sent, or the default when ``None``.

        Raises:
            SERequestFilterInvalidState: When it is not a text.
        """
        return cls._checked_text("state", value, SERequestFilterInvalidState)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def filters(self) -> Dict[str, str]:
        """Return the filters of the list that were sent, by name.

        Returns:
            Dict[str, str]: The ``company``, ``kind`` and ``state`` filters that were sent, in that order.
        """
        sent = (
            ("company", self.company.value if self.company is not None else None),
            ("kind", self.kind),
            ("state", self.state),
        )
        return {name: value for name, value in sent if value is not None}
